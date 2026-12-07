Rails.application.routes.draw do
  get "/eligibility", to: "eligibility#show"
end
