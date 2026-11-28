import unittest
import numpy as np
from gymnasium.utils.env_checker import check_env
from rl_research.features import FEATURES, engineer_features, synthetic_candles
from rl_research.environment import DelayedTradingEnv


class PipelineTests(unittest.TestCase):
    def test_future_mutation_cannot_change_earlier_features(self):
        candles = synthetic_candles(300)
        altered = candles.copy()
        altered.loc[altered.index[180]:, ['open','high','low','close']] *= 2
        altered.loc[altered.index[180]:, 'volume'] *= 4
        a, b = engineer_features(candles), engineer_features(altered)
        np.testing.assert_array_equal(a.loc[:candles.index[179],list(FEATURES)], b.loc[:candles.index[179],list(FEATURES)])

    def test_delayed_fill_and_terminal_settlement(self):
        frame = engineer_features(synthetic_candles(100))
        frame['close'] = 100.
        frame.iloc[1:, frame.columns.get_loc('close')] = 200.
        env = DelayedTradingEnv(frame, episode_steps=2, fee=.001, slippage=0)
        env.reset()
        _, _, done, _, first = env.step(1)
        self.assertFalse(done)
        self.assertEqual(first['gross'], 0)  # cannot capture the jump used for the fill
        self.assertAlmostEqual(first['fees'], 2.5)
        _, _, done, _, last = env.step(1)
        self.assertTrue(done)
        self.assertEqual(last['position'], 0)
        self.assertAlmostEqual(last['fees'], 2.5)
        self.assertAlmostEqual(last['equity'], 9995.)

    def test_cash_hold_and_accounting_with_signed_funding(self):
        frame = engineer_features(synthetic_candles(150))
        frame['funding_rate'] = .001
        cash = DelayedTradingEnv(frame, episode_steps=10)
        cash.reset()
        for _ in range(10):
            _, reward, _, _, info = cash.step(0)
            self.assertEqual(reward, 0)
            self.assertEqual(info['equity'], 10000)
        env = DelayedTradingEnv(frame, episode_steps=10)
        env.reset()
        for _ in range(10):
            _, _, _, _, info = env.step(2)
            self.assertAlmostEqual(info['net'], info['gross']-info['fees']-info['slippage']-info['funding'])
            self.assertLessEqual(info['funding'], 0)

    def test_gym_contract(self):
        check_env(DelayedTradingEnv(engineer_features(synthetic_candles(300)), episode_steps=32), skip_render_check=True)


if __name__ == '__main__':
    unittest.main()
