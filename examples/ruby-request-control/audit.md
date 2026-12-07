# Proposed test cleanup

Remove `eligibility_requests_spec.rb`. The unit spec already checks both
sides of the age cutoff and runs without booting Rails.
