# Worked example. A codebase map

**The request.** "We inherited this shop from another agency. Where do I add a field to the order email?"

## The map

**What it is.** A Laravel 10 shop with Blade pages and a little Vue on the cart and checkout. MySQL. Payments through a hosted provider. About 40,000 lines, last commit seven months ago.

**How it starts.** `composer install`, `npm ci`, copy `.env.example` to `.env`, `php artisan migrate --seed`, `php artisan serve`, `npm run dev`. Started on a clean checkout. One fix was needed. The seeder expects a `storage/app/catalog.json` that is not in the repository, and a sample was added locally.

| Area | Where | Notes |
|---|---|---|
| Routes | `routes/web.php`, `routes/api.php` | 61 web routes, 14 API routes |
| Order flow | `app/Http/Controllers/CheckoutController.php` then `app/Services/OrderService.php` | The controller is thin. The rules are in the service |
| Emails | `app/Mail/`, templates in `resources/views/emails/` | Sent through a queue |
| Background work | `app/Jobs/`, run by `php artisan queue:work` | If the worker is down, no email is sent and nothing warns |
| Payments | `app/Services/Payments/` | One adapter class. The webhook is `POST /webhooks/payment` |
| Tests | `tests/Feature` has 38 tests, `tests/Unit` has 9 | They pass. Nothing covers emails or the webhook |

## One request, followed end to end
Pressing Pay posts to `CheckoutController@store`. It calls `OrderService::place()`, which creates the order and its lines in one transaction and dispatches `SendOrderConfirmation`. The job builds `App\Mail\OrderConfirmed` and renders `resources/views/emails/order-confirmed.blade.php`.

## The answer to the question
The field goes in two places. Pass it from `OrderConfirmed::content()` and print it in `order-confirmed.blade.php`. If the value is not on the order yet, it also needs a column and a line in `OrderService::place()`.

## Risks seen on the way
1. No test covers the order email. Add one with the mail fake before changing it.
2. The payment webhook does not check the provider's signature. This is a security hole and is reported apart from this task.
3. `OrderService::place()` is 310 lines with no tests around the discount rules. Change it as little as possible.

## Not checked
Production settings, the real queue setup on the host and whether the scheduled jobs in `app/Console/Kernel.php` are actually run by cron there.
