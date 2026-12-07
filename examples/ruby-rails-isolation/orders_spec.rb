require "rails_helper"

RSpec.describe "Order checkout", type: :system do
  before(:all) do
    @order = FactoryBot.create(:order)
  end

  it "shows the receipt after submitting the order" do
    visit order_path(@order)
    click_button "Place order"
    sleep 3
    expect(page).to have_text("Receipt for order #{@order.id}")
  end

  it "shows a new order as unsubmitted" do
    visit order_path(@order)
    expect(page).to have_text("Awaiting checkout")
  end
end
