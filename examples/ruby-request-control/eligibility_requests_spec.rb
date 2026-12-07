require "rails_helper"

RSpec.describe "Eligibility endpoint", type: :request do
  it "returns an eligible result over HTTP for an applicant who is exactly 18" do
    get "/eligibility", params: { age: 18 }

    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq("eligible" => true)
  end

  it "returns an ineligible result over HTTP for an applicant below the cutoff" do
    get "/eligibility", params: { age: 17 }

    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq("eligible" => false)
  end
end
