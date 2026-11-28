"""Static v176 execution methods on current pinned parent; no historical launcher."""
from trading_env import CryptoTradingEnv

class ExecutionBase(CryptoTradingEnv):
    def _has_adverse_open_gap(self, pos, raw_price):
        import math
        import numpy as np
        if not self.enable_gap_risk:
            raise ValueError('Gap-stop settlement requested while gap risk is disabled')
        step = self.current_step
        direction = pos['direction']
        if not isinstance(step, (int, np.integer)) or isinstance(step, bool) or step < 1 or (step >= len(self.raw_open)) or (step >= len(self.raw_close)) or (direction not in (-1, 1)) or isinstance(direction, (bool, np.bool_)):
            raise ValueError('Invalid gap-stop step/direction')
        previous = float(self.raw_close[step - 1])
        opening = float(self.raw_open[step])
        stop = float(pos['sl'])
        fill = float(raw_price)
        if not all((math.isfinite(v) and v > 0 for v in (previous, opening, stop, fill))):
            raise ValueError('Gap-stop prices must be finite and positive')
        if fill != opening or (direction == 1 and opening > stop) or (direction == -1 and opening < stop):
            raise ValueError('Gap-stop raw fill/trigger does not match current open')
        return opening < previous if direction == 1 else opening > previous

    def _close_position(self, pos, raw_price, reason):
        """Close position. raw_price is the unmodified market price.
        Spread and slippage are applied here ONCE based on reason."""
        is_stop = reason in ['sl', 'gap_sl', 'margin_call', 'liquidation']
        is_tp = reason in ['tp', 'gap_tp']
        if is_tp:
            spread = 0.0
            slip = 0.0
            applicable_fee = getattr(self, 'maker_fee', self.transaction_fee * 0.25)
        else:
            known_step = max(0, self.current_step - 1) if reason in ('sl', 'gap_sl') else self.current_step
            spread = self._get_spread(self.current_step, raw_price, known_step)
            slip = self._get_slippage(self.current_step, pos['size_pct'], is_stop=is_stop, execution_price=raw_price, information_step=known_step)
            applicable_fee = self.transaction_fee
        if reason == 'liquidation':
            slip *= 1.5
        elif reason == 'gap_sl' and self._has_adverse_open_gap(pos, raw_price):
            slip *= 1.5
        if pos['direction'] == 1:
            adj_exit = raw_price - spread / 2 - slip
            borrowed = pos['cost_basis'] * (self.leverage - 1)
            gross = pos['crypto'] * max(adj_exit, 0.01)
            exit_fee = gross * applicable_fee
            net_gross = gross - exit_fee
            returned_cash = net_gross - borrowed
        else:
            adj_exit = raw_price + spread / 2 + slip
            gross_pnl = pos['crypto'] * (pos['entry'] - adj_exit)
            exit_fee = pos['crypto'] * adj_exit * applicable_fee
            returned_cash = pos['cost_basis'] + gross_pnl - exit_fee
        realized_pnl = returned_cash - pos['cost_basis'] - pos['fees_paid'] - pos['funding_paid']
        self.balance += returned_cash
        self.realized_pnl_history.append(realized_pnl)
        self.closed_trade_rewards.append(realized_pnl)
        self.last_exit_step = self.current_step
        dir_str = 'LONG' if pos['direction'] == 1 else 'SHORT'
        self._log_realtime_trade(f"[CLOSE] Step: {self.current_step} | {dir_str} | Reason: {reason.upper()} | Entry: {pos['entry']:.2f} -> Exit: {adj_exit:.2f} | PnL: ${realized_pnl:.2f}")
        self.episode_trades.append({'trade_id': len(self.episode_trades) + 1, 'step': self.current_step, 'entry_step': pos['entry_step'], 'direction': pos['direction'], 'entry_price': pos['entry'], 'exit_price': adj_exit, 'position_size': pos['size_pct'], 'leverage': self.leverage, 'gross_pnl': realized_pnl + exit_fee + pos['fees_paid'] + pos['funding_paid'], 'fees': exit_fee + pos['fees_paid'], 'funding': pos['funding_paid'], 'slippage': slip * pos['crypto'] + pos.get('entry_slippage_cost', 0.0), 'exit_slippage_per_unit': slip, 'quantity': pos['crypto'], 'pnl': realized_pnl, 'holding_duration': self.current_step - pos['entry_step'], 'reason': reason})
        self.tp_bonus_history.append(0.0)
        if len(self.realized_pnl_history) > 1000:
            self.realized_pnl_history = self.realized_pnl_history[-500:]
            self.closed_trade_rewards = self.closed_trade_rewards[-500:]
            self.tp_bonus_history = self.tp_bonus_history[-500:]
        if realized_pnl < 0:
            self.consecutive_losses += 1
        else:
            self.consecutive_losses = 0
        return realized_pnl
