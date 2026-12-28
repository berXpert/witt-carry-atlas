# Adaptive grouping before rerunning the length control

After consuming h base-three digits, group the next
1 + floor(h/2) digits. I predict that every single
group costs O(i) via cubic primitive bounds and this
gives a polylogarithmic factor above the quadratic
bound. Test the previous widths and actual words
with all contiguous groupings optimized, as well as
the adaptive choice forced at width twelve.
