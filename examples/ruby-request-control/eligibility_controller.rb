class EligibilityController < ApplicationController
  def show
    render json: { eligible: Eligibility.allowed?(params[:age].to_i) }
  end
end
