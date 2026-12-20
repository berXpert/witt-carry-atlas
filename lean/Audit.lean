import WittCarryAtlas

/-! Run with `lake env lean Audit.lean` to inspect the exported results. -/

#print axioms WittCarryAtlas.HasOrder
#print axioms WittCarryAtlas.not_hasOrder_zero
#print axioms WittCarryAtlas.HasOrder.coeff_ne_zero
#print axioms WittCarryAtlas.hasOrder_iff
#print axioms WittCarryAtlas.lt_order_iff
#print axioms WittCarryAtlas.HasOrder.mul
#print axioms WittCarryAtlas.HasOrder.sq
#print axioms WittCarryAtlas.HasOrder.coeff_sq
#print axioms WittCarryAtlas.HasOrder.sub_of_ne
#print axioms WittCarryAtlas.HasOrder.sub_of_coeff_ne
#print axioms WittCarryAtlas.HasOrder.lt_sub_iff

#print axioms WittCarryAtlas.Ternary.IsSign
#print axioms WittCarryAtlas.Ternary.order_of_ne
#print axioms WittCarryAtlas.Ternary.cancels_iff
#print axioms WittCarryAtlas.Ternary.unique_cancelling_sign
#print axioms WittCarryAtlas.Ternary.order_gt_iff
#print axioms WittCarryAtlas.Ternary.order_of_other_sign
#print axioms WittCarryAtlas.Ternary.tie_iff_orders_ne

#print axioms WittCarryAtlas.Examples.one_step_rise
#print axioms WittCarryAtlas.Examples.complete_cancellation
