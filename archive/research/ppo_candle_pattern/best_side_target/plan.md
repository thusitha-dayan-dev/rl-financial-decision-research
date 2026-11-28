# Best available trade versus WAIT
Use the saved reset-Adam comparator for seeds 42, 43 and 44. Only replace summed softmax trade probability with sigmoid((max(long_cash, short_cash) - wait_cash) / 10). The unchanged eight completed closes are the only actor inputs. Use counterfactual simulator cash only as supervision and scoring. Verify unchanged binary classes and initial probabilities on all banks before the first update per seed.
 
Run three disposable actor copies on CUDA, each for exactly 1,280 full-batch updates on the same 256 fit charts. Keep weights, empty Adam state, settings, clipping, scaling, loss form and row order matched. Only the final endpoint counts. No extensions. No additional control fits, PPO or simulator steps.
 
Use P(enter)>0.50. Count groups correct only if every chart in the group is correct. Each seed must reach at least 75% each for profitable ENTER groups and no-edge WAIT groups separately in each of the three reused evaluation banks. All three seeds must pass for a consistent result. Report fit and bank support, score changes and partial gains. No cutoff tuning or joint directional/economic claim. Record one next decision from the result.
