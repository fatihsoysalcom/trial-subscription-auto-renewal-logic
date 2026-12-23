import datetime

class Subscription:
    def __init__(self, user_id, start_date, trial_period_days, is_canceled=False):
        self.user_id = user_id
        self.start_date = start_date
        self.trial_period_days = trial_period_days
        self.is_canceled = is_canceled
        self.renewal_date = start_date + datetime.timedelta(days=trial_period_days)

    def should_auto_renew(self, current_date):
        # This is the core logic: auto-renew if the trial hasn't been canceled
        # and the renewal date has passed.
        if not self.is_canceled and current_date >= self.renewal_date:
            return True
        return False

    def cancel_trial(self):
        self.is_canceled = True
        print(f"Trial for user {self.user_id} has been canceled.")

# --- Simulation --- 

# Scenario 1: User forgets to cancel
user1_trial_start = datetime.date(2023, 10, 1)
user1_subscription = Subscription(user_id="alice", start_date=user1_trial_start, trial_period_days=14)

# Simulate a date after the trial period ends
simulated_date_after_trial = datetime.date(2023, 10, 20)

print(f"--- User: {user1_subscription.user_id} ---")
print(f"Trial started: {user1_subscription.start_date}")
print(f"Trial period: {user1_subscription.trial_period_days} days")
print(f"Renewal date: {user1_subscription.renewal_date}")
print(f"Is canceled: {user1_subscription.is_canceled}")

if user1_subscription.should_auto_renew(simulated_date_after_trial):
    print(f"Auto-renewal for user {user1_subscription.user_id} is triggered.") # This is the monetization point
else:
    print(f"No auto-renewal for user {user1_subscription.user_id} at this time.")

print("\n")

# Scenario 2: User actively cancels
user2_trial_start = datetime.date(2023, 10, 1)
user2_subscription = Subscription(user_id="bob", start_date=user2_trial_start, trial_period_days=14)
user2_subscription.cancel_trial()

print(f"--- User: {user2_subscription.user_id} ---")
print(f"Trial started: {user2_subscription.start_date}")
print(f"Trial period: {user2_subscription.trial_period_days} days")
print(f"Renewal date: {user2_subscription.renewal_date}")
print(f"Is canceled: {user2_subscription.is_canceled}")

if user2_subscription.should_auto_renew(simulated_date_after_trial):
    print(f"Auto-renewal for user {user2_subscription.user_id} is triggered.")
else:
    print(f"No auto-renewal for user {user2_subscription.user_id} at this time.") # This demonstrates refusal to monetize forgotten cancellations
