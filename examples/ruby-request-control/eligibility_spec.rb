require_relative "eligibility"

RSpec.describe Eligibility do
  it "allows an applicant who is exactly 18" do
    expect(described_class.allowed?(18)).to be(true)
  end

  it "rejects an applicant who is one year below the cutoff" do
    expect(described_class.allowed?(17)).to be(false)
  end
end
