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

#print axioms WittCarryAtlas.Witt.response
#print axioms WittCarryAtlas.Witt.map_response
#print axioms WittCarryAtlas.Witt.coeff_add_of_zero_below
#print axioms WittCarryAtlas.Witt.response_congr
#print axioms WittCarryAtlas.Witt.add_teichmuller_coeff_congr

#print axioms WittCarryAtlas.Witt.input
#print axioms WittCarryAtlas.Witt.input_zero
#print axioms WittCarryAtlas.Witt.input_interior
#print axioms WittCarryAtlas.Witt.input_padding
#print axioms WittCarryAtlas.Witt.input_append_zero
#print axioms WittCarryAtlas.Witt.input_nil
#print axioms WittCarryAtlas.Witt.U
#print axioms WittCarryAtlas.Witt.A
#print axioms WittCarryAtlas.Witt.B
#print axioms WittCarryAtlas.Witt.d
#print axioms WittCarryAtlas.Witt.e
#print axioms WittCarryAtlas.Witt.d_eq_iff
#print axioms WittCarryAtlas.Witt.e_eq_iff
#print axioms WittCarryAtlas.Witt.U_eq_coeff
#print axioms WittCarryAtlas.Witt.B_eq_sub_coeff
#print axioms WittCarryAtlas.Witt.response_append

#print axioms WittCarryAtlas.Ternary.response_one
#print axioms WittCarryAtlas.Ternary.U_nil
#print axioms WittCarryAtlas.Ternary.d_nil

#print axioms WittCarryAtlas.Witt.coeff_add_verschiebung_iterate
#print axioms WittCarryAtlas.Witt.input_append_digit
#print axioms WittCarryAtlas.Witt.U_append_zero
#print axioms WittCarryAtlas.Witt.U_append_digit
#print axioms WittCarryAtlas.Ternary.teichmuller_carry
#print axioms WittCarryAtlas.Ternary.U_append_sign

#print axioms WittCarryAtlas.order_sub_of_ne
#print axioms WittCarryAtlas.Ternary.d_append_sign_of_ne
#print axioms WittCarryAtlas.Ternary.d_append_sign_eq_top_iff
#print axioms WittCarryAtlas.Ternary.d_append_sign_gt_iff
#print axioms WittCarryAtlas.Ternary.d_append_other_sign
#print axioms WittCarryAtlas.Ternary.unique_cancelling_digit
#print axioms WittCarryAtlas.Ternary.children_ne_iff_finite_tie

#print axioms WittCarryAtlas.Witt.d_append_zero_eq_top_iff
#print axioms WittCarryAtlas.Witt.d_append_zero_of_ne
#print axioms WittCarryAtlas.Witt.d_append_zero_gt_iff
#print axioms WittCarryAtlas.Witt.d_append_zero_of_coeff_ne

#print axioms WittCarryAtlas.HasOrder.coeff_sq_succ
#print axioms WittCarryAtlas.Certificates.Table
#print axioms WittCarryAtlas.Certificates.entry
#print axioms WittCarryAtlas.Certificates.conv
#print axioms WittCarryAtlas.Certificates.conv_coeff
#print axioms WittCarryAtlas.Certificates.digit
#print axioms WittCarryAtlas.Certificates.check
#print axioms WittCarryAtlas.Certificates.word
#print axioms WittCarryAtlas.Certificates.check_sound
#print axioms WittCarryAtlas.Certificates.A_coeff
#print axioms WittCarryAtlas.Certificates.B_coeff
#print axioms WittCarryAtlas.Certificates.first_of_prefix
#print axioms WittCarryAtlas.Certificates.above_of_prefix

#print axioms WittCarryAtlas.Examples.witness_1
#print axioms WittCarryAtlas.Examples.branch_coeffs
#print axioms WittCarryAtlas.Examples.witness_11
#print axioms WittCarryAtlas.Examples.witness_12

#print axioms WittCarryAtlas.Certificates.square_prefix

#print axioms WittCarryAtlas.Ternary.second_difference
#print axioms WittCarryAtlas.Ternary.A_sibling_sum
#print axioms WittCarryAtlas.Ternary.A_sibling_difference
#print axioms WittCarryAtlas.Ternary.B_sibling_difference
#print axioms WittCarryAtlas.Ternary.repeated_difference
#print axioms WittCarryAtlas.Ternary.B_sibling_coeff
#print axioms WittCarryAtlas.Ternary.repeated_difference_coeff
#print axioms WittCarryAtlas.Ternary.repeated_difference_order

#print axioms WittCarryAtlas.Examples.prefix_10
#print axioms WittCarryAtlas.Examples.witness_101
#print axioms WittCarryAtlas.Examples.witness_102
#print axioms WittCarryAtlas.Examples.terms_101
#print axioms WittCarryAtlas.Examples.terms_102
#print axioms WittCarryAtlas.Examples.second_1011
#print axioms WittCarryAtlas.Examples.second_1022

#print axioms WittCarryAtlas.Examples.cancels_101
#print axioms WittCarryAtlas.Examples.cancels_102
#print axioms WittCarryAtlas.Examples.parent_sign_break
#print axioms WittCarryAtlas.Examples.comparison_break
#print axioms WittCarryAtlas.Examples.first_split
#print axioms WittCarryAtlas.Examples.witness_1011
#print axioms WittCarryAtlas.Examples.witness_1022
#print axioms WittCarryAtlas.Examples.witness_1012
#print axioms WittCarryAtlas.Examples.witness_1021

#print axioms WittCarryAtlas.HasOrder.coeff_mul

#print axioms WittCarryAtlas.Certificates.mul_prefix

#print axioms WittCarryAtlas.Ternary.repeated_separation

#print axioms WittCarryAtlas.Ternary.add_one_coord
#print axioms WittCarryAtlas.Ternary.difference_ghost
#print axioms WittCarryAtlas.Ternary.difference_ghost_two
#print axioms WittCarryAtlas.Ternary.difference_coords
#print axioms WittCarryAtlas.Ternary.prescribe_difference
#print axioms WittCarryAtlas.Ternary.differenceRow
#print axioms WittCarryAtlas.Ternary.auxC
#print axioms WittCarryAtlas.Ternary.differenceRow_head
#print axioms WittCarryAtlas.Ternary.B_append_zero

#print axioms WittCarryAtlas.Ternary.zero_of_d_top
#print axioms WittCarryAtlas.Ternary.zero_first_of_gt
#print axioms WittCarryAtlas.Ternary.zero_product
#print axioms WittCarryAtlas.Ternary.zero_of_aux_gt
#print axioms WittCarryAtlas.Ternary.zero_iff_aux_gt
#print axioms WittCarryAtlas.Ternary.zero_second_of_rise

#print axioms WittCarryAtlas.Certificates.auxC_coeff

#print axioms WittCarryAtlas.Examples.next_10110
#print axioms WittCarryAtlas.Examples.aux_1011
#print axioms WittCarryAtlas.Examples.aux_1022

#print axioms WittCarryAtlas.Examples.witness_10110
#print axioms WittCarryAtlas.Examples.witness_10220

#print axioms WittCarryAtlas.Ternary.first_of_square_lt

#print axioms WittCarryAtlas.Ternary.B_sibling_first
#print axioms WittCarryAtlas.Ternary.B_sibling_separation

#print axioms WittCarryAtlas.Examples.second_101101
#print axioms WittCarryAtlas.Examples.second_102201

#print axioms WittCarryAtlas.Examples.witness_101101
#print axioms WittCarryAtlas.Examples.witness_101102
#print axioms WittCarryAtlas.Examples.witness_102201
#print axioms WittCarryAtlas.Examples.witness_102202
#print axioms WittCarryAtlas.Examples.B_split_10110
#print axioms WittCarryAtlas.Examples.B_split_10220

#print axioms WittCarryAtlas.le_order_iff
#print axioms WittCarryAtlas.order_add_ge
#print axioms WittCarryAtlas.order_sub_ge
#print axioms WittCarryAtlas.order_mul_ge
#print axioms WittCarryAtlas.order_pow_ge
#print axioms WittCarryAtlas.coeff_mul_of_order_ge

#print axioms WittCarryAtlas.Ternary.add_teichmuller_two
#print axioms WittCarryAtlas.Ternary.B_append_sign
#print axioms WittCarryAtlas.Ternary.B_sibling_from_units
#print axioms WittCarryAtlas.Ternary.K
#print axioms WittCarryAtlas.Ternary.A_repeat_sign

#print axioms WittCarryAtlas.Ternary.repeat_prefix
#print axioms WittCarryAtlas.Ternary.repeat_order_of_K_lt
#print axioms WittCarryAtlas.Ternary.B_of_K_ge
#print axioms WittCarryAtlas.Ternary.repeat_at_six
#print axioms WittCarryAtlas.Ternary.repeat_gt_iff
#print axioms WittCarryAtlas.Ternary.repeat_sign_cases
#print axioms WittCarryAtlas.Ternary.repeat_gt_iff_of_symmetry

#print axioms WittCarryAtlas.Ternary.differenceRow_append_zero
#print axioms WittCarryAtlas.Ternary.auxC_append_zero
#print axioms WittCarryAtlas.Ternary.auxC_zero_precision
#print axioms WittCarryAtlas.Ternary.symmetry_from_predecessor
#print axioms WittCarryAtlas.Ternary.repeat_after_zero_iff

#print axioms WittCarryAtlas.Examples.predecessor_111
#print axioms WittCarryAtlas.Examples.bounds_1110
#print axioms WittCarryAtlas.Examples.neither_1110

#print axioms WittCarryAtlas.Witt.response_coeff_zero
#print axioms WittCarryAtlas.Witt.integral_response_top
#print axioms WittCarryAtlas.Witt.response_top
#print axioms WittCarryAtlas.Witt.A_top
#print axioms WittCarryAtlas.Witt.B_top
#print axioms WittCarryAtlas.Witt.A_ne_zero
#print axioms WittCarryAtlas.Witt.B_ne_zero
#print axioms WittCarryAtlas.Witt.d_bounds
#print axioms WittCarryAtlas.Witt.e_bounds
#print axioms WittCarryAtlas.Witt.d_eq_natTrailingDegree
#print axioms WittCarryAtlas.Witt.e_eq_natTrailingDegree
#print axioms WittCarryAtlas.Witt.d_ne_top
#print axioms WittCarryAtlas.Witt.e_ne_top
#print axioms WittCarryAtlas.Ternary.B_sibling_separation_word
#print axioms WittCarryAtlas.Ternary.repeated_separation_word

#print axioms WittCarryAtlas.Witt.row
#print axioms WittCarryAtlas.Witt.wordRow
#print axioms WittCarryAtlas.Witt.advance
#print axioms WittCarryAtlas.Witt.shift_add_digit
#print axioms WittCarryAtlas.Witt.suffix_append
#print axioms WittCarryAtlas.Witt.row_zero
#print axioms WittCarryAtlas.Witt.row_advance
#print axioms WittCarryAtlas.Witt.ghost_shift
#print axioms WittCarryAtlas.Witt.ghost_row_advance

#print axioms WittCarryAtlas.Witt.integralInput
#print axioms WittCarryAtlas.Witt.integral_padding
#print axioms WittCarryAtlas.Witt.integralSuffix
#print axioms WittCarryAtlas.Witt.integralSuffix_append
#print axioms WittCarryAtlas.Witt.reduce_integralInput
#print axioms WittCarryAtlas.Witt.reduce_integralSuffix
#print axioms WittCarryAtlas.Witt.reduce_wordRow

#print axioms WittCarryAtlas.Witt.rational
#print axioms WittCarryAtlas.Witt.scaled
#print axioms WittCarryAtlas.Witt.carryF
#print axioms WittCarryAtlas.Witt.residual
#print axioms WittCarryAtlas.Witt.normalized
#print axioms WittCarryAtlas.Witt.scaled_mul
#print axioms WittCarryAtlas.Witt.scaled_sub
#print axioms WittCarryAtlas.Witt.normalized_shift
#print axioms WittCarryAtlas.Witt.normalized_advance
#print axioms WittCarryAtlas.Witt.normalized_zero
#print axioms WittCarryAtlas.Witt.normalized_row_succ
#print axioms WittCarryAtlas.Witt.normalized_row_one
#print axioms WittCarryAtlas.Witt.residual_eq_sub
#print axioms WittCarryAtlas.Witt.residual_head
#print axioms WittCarryAtlas.Witt.residual_eq_suffix
#print axioms WittCarryAtlas.Witt.normalized_empty
#print axioms WittCarryAtlas.Witt.normalized_append

#print axioms WittCarryAtlas.Witt.negligible
#print axioms WittCarryAtlas.Witt.AgreeThrough
#print axioms WittCarryAtlas.Witt.AgreeThrough.refl
#print axioms WittCarryAtlas.Witt.AgreeThrough.symm
#print axioms WittCarryAtlas.Witt.AgreeThrough.trans
#print axioms WittCarryAtlas.Witt.AgreeThrough.mono
#print axioms WittCarryAtlas.Witt.AgreeThrough.add
#print axioms WittCarryAtlas.Witt.AgreeThrough.sub
#print axioms WittCarryAtlas.Witt.AgreeThrough.neg
#print axioms WittCarryAtlas.Witt.AgreeThrough.sum
#print axioms WittCarryAtlas.Witt.negligible_int
#print axioms WittCarryAtlas.Witt.LiftEq
#print axioms WittCarryAtlas.Witt.LiftEq.refl
#print axioms WittCarryAtlas.Witt.LiftEq.symm
#print axioms WittCarryAtlas.Witt.LiftEq.trans
#print axioms WittCarryAtlas.Witt.LiftEq.add
#print axioms WittCarryAtlas.Witt.LiftEq.sub
#print axioms WittCarryAtlas.Witt.LiftEq.sum
#print axioms WittCarryAtlas.Witt.LiftEq.agree

#print axioms WittCarryAtlas.Witt.reducePoly
#print axioms WittCarryAtlas.Witt.reduce_eq_iff
#print axioms WittCarryAtlas.Witt.pow_lift_dvd
#print axioms WittCarryAtlas.Witt.scaled_pow_congr
#print axioms WittCarryAtlas.Witt.carryF_congr
#print axioms WittCarryAtlas.Witt.residual_congr
#print axioms WittCarryAtlas.Witt.residual_integral
#print axioms WittCarryAtlas.Witt.normalized_congr

#print axioms WittCarryAtlas.Witt.carryRow
#print axioms WittCarryAtlas.Witt.response_at_zero
#print axioms WittCarryAtlas.Witt.carryRow_eq
#print axioms WittCarryAtlas.Witt.carryRow_congr
#print axioms WittCarryAtlas.Witt.carryRow_error
#print axioms WittCarryAtlas.Witt.carryRow_advance

#print axioms WittCarryAtlas.Ternary.differenceRow_append
#print axioms WittCarryAtlas.Ternary.normalized_advance_zero
#print axioms WittCarryAtlas.Ternary.reduce_row
#print axioms WittCarryAtlas.Ternary.U_from_row

#print axioms WittCarryAtlas.Witt.row_gap
#print axioms WittCarryAtlas.Witt.integralSuffix_top
#print axioms WittCarryAtlas.Witt.integralRow_top

#print axioms WittCarryAtlas.Witt.discrepancy
#print axioms WittCarryAtlas.Witt.wordRow_gap
#print axioms WittCarryAtlas.Witt.wordRow_top
#print axioms WittCarryAtlas.Witt.wordRow_coeff_zero
#print axioms WittCarryAtlas.Witt.discrepancy_top
#print axioms WittCarryAtlas.Witt.discrepancy_coeff_zero
#print axioms WittCarryAtlas.Witt.wordRow_bounds
#print axioms WittCarryAtlas.Witt.discrepancy_bounds

#print axioms WittCarryAtlas.Witt.integralAt
#print axioms WittCarryAtlas.Witt.integralAt_inv
#print axioms WittCarryAtlas.Witt.negligible_iff_multiple
#print axioms WittCarryAtlas.Witt.negligible_mul_integralAt
#print axioms WittCarryAtlas.Witt.pow_div_negligible
#print axioms WittCarryAtlas.Witt.prod_precision

#print axioms WittCarryAtlas.Ternary.scalarD
#print axioms WittCarryAtlas.Ternary.scalarProduct
#print axioms WittCarryAtlas.Ternary.scalarD_zero_digit
#print axioms WittCarryAtlas.Ternary.scalarD_constant
#print axioms WittCarryAtlas.Ternary.scalarD_initial
#print axioms WittCarryAtlas.Ternary.scalarProduct_eq
#print axioms WittCarryAtlas.Ternary.scalarProduct_one
#print axioms WittCarryAtlas.Ternary.scalarProduct_zero
#print axioms WittCarryAtlas.Ternary.carryF_coeff_sign
#print axioms WittCarryAtlas.Ternary.scalarD_coeff_choose
#print axioms WittCarryAtlas.Ternary.scalarD_coeff_product
#print axioms WittCarryAtlas.Ternary.scalarD_above
#print axioms WittCarryAtlas.Ternary.scalarD_linear

#print axioms WittCarryAtlas.Ternary.scalarProduct_basic
#print axioms WittCarryAtlas.Ternary.scalarProduct_single
#print axioms WittCarryAtlas.Ternary.scalarProduct_pair

#print axioms WittCarryAtlas.Ternary.scalarD_ordinary
#print axioms WittCarryAtlas.Ternary.scalarD_multiple
#print axioms WittCarryAtlas.Ternary.scalarD_boundary
#print axioms WittCarryAtlas.Ternary.scalarD_odd_three
#print axioms WittCarryAtlas.Ternary.scalarD_even_three
#print axioms WittCarryAtlas.Ternary.scalarD_two_nine
#print axioms WittCarryAtlas.Ternary.scalarD_two_exact
#print axioms WittCarryAtlas.Ternary.scalarD_two_ten
#print axioms WittCarryAtlas.Ternary.scalarD_early
#print axioms WittCarryAtlas.Ternary.scalarD_even_two
#print axioms WittCarryAtlas.Ternary.scalarD_odd_four
#print axioms WittCarryAtlas.Ternary.scalarD_odd_five

#print axioms WittCarryAtlas.Ternary.scalarD_even_window
#print axioms WittCarryAtlas.Ternary.scalarD_odd_window
#print axioms WittCarryAtlas.Ternary.scalarD_even
#print axioms WittCarryAtlas.Ternary.scalarD_odd
#print axioms WittCarryAtlas.Ternary.scalarD_even_sharp
#print axioms WittCarryAtlas.Ternary.scalarD_odd_sharp
#print axioms WittCarryAtlas.Ternary.scalarD_two_sharp
#print axioms WittCarryAtlas.Ternary.scalarD_even_survivors
#print axioms WittCarryAtlas.Ternary.scalarD_odd_survivors
#print axioms WittCarryAtlas.Ternary.scalarD_two_survivors
#print axioms WittCarryAtlas.Witt.zeroLift
#print axioms WittCarryAtlas.Witt.coeff_zeroLift
#print axioms WittCarryAtlas.Witt.reduce_zeroLift
#print axioms WittCarryAtlas.Witt.AgreeThrough.comp
#print axioms WittCarryAtlas.Witt.AgreeThrough.comp_zeroLift
#print axioms WittCarryAtlas.Witt.carryF_comp
#print axioms WittCarryAtlas.Ternary.digitLift
#print axioms WittCarryAtlas.Ternary.cast_digitLift
#print axioms WittCarryAtlas.Ternary.digitLift_sign
#print axioms WittCarryAtlas.Ternary.wordGhost
#print axioms WittCarryAtlas.Ternary.scalarD_comp
#print axioms WittCarryAtlas.Ternary.wordGhost_zero
#print axioms WittCarryAtlas.Ternary.wordGhost_empty
#print axioms WittCarryAtlas.Ternary.wordGhost_append
#print axioms WittCarryAtlas.Ternary.H
#print axioms WittCarryAtlas.Ternary.H_odd
#print axioms WittCarryAtlas.Ternary.H_even
#print axioms WittCarryAtlas.Ternary.H_pos
#print axioms WittCarryAtlas.Ternary.H_split
#print axioms WittCarryAtlas.Ternary.H_step
#print axioms WittCarryAtlas.Ternary.H_gap
#print axioms WittCarryAtlas.Ternary.H_lt_pow
#print axioms WittCarryAtlas.Ternary.closedRuns
#print axioms WittCarryAtlas.Ternary.activeRun
#print axioms WittCarryAtlas.Ternary.runs
#print axioms WittCarryAtlas.Ternary.scan_zero
#print axioms WittCarryAtlas.Ternary.scan_unit
#print axioms WittCarryAtlas.Ternary.activeRun_units
#print axioms WittCarryAtlas.Ternary.scan_run
#print axioms WittCarryAtlas.Ternary.runs_units
#print axioms WittCarryAtlas.Ternary.closedWeight
#print axioms WittCarryAtlas.Ternary.W
#print axioms WittCarryAtlas.Ternary.W_prod
#print axioms WittCarryAtlas.Ternary.closedWeight_pos
#print axioms WittCarryAtlas.Ternary.W_pos
#print axioms WittCarryAtlas.Ternary.W_zero
#print axioms WittCarryAtlas.Ternary.W_run
#print axioms WittCarryAtlas.Ternary.W_suffix
#print axioms WittCarryAtlas.Ternary.W_le_H
#print axioms WittCarryAtlas.Ternary.evenSum
#print axioms WittCarryAtlas.Ternary.evenSum_append
#print axioms WittCarryAtlas.Ternary.mu
#print axioms WittCarryAtlas.Ternary.runs_zero
#print axioms WittCarryAtlas.Ternary.activeRun_eq_nil_iff
#print axioms WittCarryAtlas.Ternary.runs_run
#print axioms WittCarryAtlas.Ternary.runs_all_zero
#print axioms WittCarryAtlas.Ternary.W_all_zero
#print axioms WittCarryAtlas.Ternary.runSign
#print axioms WittCarryAtlas.Ternary.runSign_append
#print axioms WittCarryAtlas.Ternary.runSign_sq
#print axioms WittCarryAtlas.Ternary.AtWeight
#print axioms WittCarryAtlas.Ternary.AtWeight.congr
#print axioms WittCarryAtlas.Ternary.AtWeight.sub
#print axioms WittCarryAtlas.Ternary.AtWeight.lower
#print axioms WittCarryAtlas.Ternary.atWeight_rational
#print axioms WittCarryAtlas.Ternary.AtWeight.comp
#print axioms WittCarryAtlas.Ternary.scalar_unit_at
#print axioms WittCarryAtlas.Ternary.scalar_zero_at
#print axioms WittCarryAtlas.Ternary.runPhase
#print axioms WittCarryAtlas.Ternary.runPhase_zero
#print axioms WittCarryAtlas.Ternary.pow_H
#print axioms WittCarryAtlas.Ternary.runPhase_append
#print axioms WittCarryAtlas.Ternary.wordGhost_at
#print axioms WittCarryAtlas.Ternary.run_law
#print axioms WittCarryAtlas.Ternary.A_below_W
#print axioms WittCarryAtlas.Ternary.coeff_W_zero
#print axioms WittCarryAtlas.Ternary.coeff_W_run
#print axioms WittCarryAtlas.Ternary.coeff_W_sq
#print axioms WittCarryAtlas.Ternary.coeff_W_all_zero
#print axioms WittCarryAtlas.Ternary.d_gt_W_iff
#print axioms WittCarryAtlas.Ternary.d_eq_W_iff
#print axioms WittCarryAtlas.Ternary.wordGhost_internal
#print axioms WittCarryAtlas.Ternary.wordGhost_initial
#print axioms WittCarryAtlas.Ternary.internal_power_bound
#print axioms WittCarryAtlas.Ternary.initial_power_bound
#print axioms WittCarryAtlas.Ternary.displacement_of_no_cancel
#print axioms WittCarryAtlas.Ternary.internal_power_displaced
#print axioms WittCarryAtlas.Ternary.initial_power_displaced
#print axioms WittCarryAtlas.Ternary.posEven
#print axioms WittCarryAtlas.Ternary.H_split_cost
#print axioms WittCarryAtlas.Ternary.H_step_cost
#print axioms WittCarryAtlas.Ternary.H_gap_pair
#print axioms WittCarryAtlas.Ternary.H_gap_other
#print axioms WittCarryAtlas.Ternary.H_pow_cost
#print axioms WittCarryAtlas.Ternary.Through
#print axioms WittCarryAtlas.Ternary.Through.transfer
#print axioms WittCarryAtlas.Ternary.Through.sub
#print axioms WittCarryAtlas.Ternary.Through.change
#print axioms WittCarryAtlas.Ternary.through_int
#print axioms WittCarryAtlas.Ternary.Through.head
#print axioms WittCarryAtlas.Ternary.AtWeight.below
#print axioms WittCarryAtlas.Ternary.ghost_after_zero
#print axioms WittCarryAtlas.Ternary.ghost_shift_gap
#print axioms WittCarryAtlas.Ternary.ghost_empty_gap
#print axioms WittCarryAtlas.Ternary.ghost_start_odd
#print axioms WittCarryAtlas.Ternary.A_trailing_zero
#print axioms WittCarryAtlas.Ternary.ghost_odd_window
#print axioms WittCarryAtlas.Ternary.square_frobenius_window
#print axioms WittCarryAtlas.Ternary.ghost_even_window
#print axioms WittCarryAtlas.Ternary.A_run_window
#print axioms WittCarryAtlas.Ternary.blocks
#print axioms WittCarryAtlas.Ternary.validBlocks
#print axioms WittCarryAtlas.Ternary.baseWord
#print axioms WittCarryAtlas.Ternary.blocks_spec
#print axioms WittCarryAtlas.Ternary.base_boundary
#print axioms WittCarryAtlas.Ternary.base_weight
#print axioms WittCarryAtlas.Ternary.paired
#print axioms WittCarryAtlas.Ternary.hasPair
#print axioms WittCarryAtlas.Ternary.crossing
#print axioms WittCarryAtlas.Ternary.pair_weight
#print axioms WittCarryAtlas.Ternary.ghost_crossing
#print axioms WittCarryAtlas.Ternary.block_window
#print axioms WittCarryAtlas.Ternary.base_coeff
#print axioms WittCarryAtlas.Ternary.crossing_below
#print axioms WittCarryAtlas.Ternary.A_gap
#print axioms WittCarryAtlas.Ternary.d_gap
#print axioms WittCarryAtlas.Ternary.d_gap_no_pair
#print axioms WittCarryAtlas.Ternary.nonzeroCount
#print axioms WittCarryAtlas.Ternary.four_dvd_H
#print axioms WittCarryAtlas.Ternary.pair_dvd_weight
#print axioms WittCarryAtlas.Ternary.boundary_pair
#print axioms WittCarryAtlas.Ternary.rise_four_dvd
#print axioms WittCarryAtlas.Ternary.weight_count
#print axioms WittCarryAtlas.Ternary.power_digit_bound
#print axioms WittCarryAtlas.Ternary.d_ne_three
#print axioms WittCarryAtlas.Ternary.d_all_zero
#print axioms WittCarryAtlas.Ternary.boundary_divisibility
#print axioms WittCarryAtlas.Ternary.Boundary
#print axioms WittCarryAtlas.Ternary.Boundary.change
#print axioms WittCarryAtlas.Ternary.Boundary.zero
#print axioms WittCarryAtlas.Ternary.Boundary.add
#print axioms WittCarryAtlas.Ternary.Boundary.scale
#print axioms WittCarryAtlas.Ternary.Boundary.at_order
#print axioms WittCarryAtlas.Ternary.Boundary.pow
#print axioms WittCarryAtlas.Ternary.Boundary.exact_iff
#print axioms WittCarryAtlas.Ternary.blockSign
#print axioms WittCarryAtlas.Ternary.crossSign
#print axioms WittCarryAtlas.Ternary.boundarySign
#print axioms WittCarryAtlas.Ternary.blockSign_eq
#print axioms WittCarryAtlas.Ternary.crossing_signed
#print axioms WittCarryAtlas.Ternary.signed_boundary
#print axioms WittCarryAtlas.Ternary.blockSign_word
#print axioms WittCarryAtlas.Ternary.boundarySign_zero
#print axioms WittCarryAtlas.Ternary.boundary_iff
#print axioms WittCarryAtlas.Ternary.survives
#print axioms WittCarryAtlas.Ternary.neighborTest
#print axioms WittCarryAtlas.Ternary.boundaryDigits
#print axioms WittCarryAtlas.Ternary.blockSign_ne_iff
#print axioms WittCarryAtlas.Ternary.first_cancel_test
#print axioms WittCarryAtlas.Ternary.boundary_digits_iff
#print axioms WittCarryAtlas.Ternary.opposed
#print axioms WittCarryAtlas.Ternary.narrow_interval
