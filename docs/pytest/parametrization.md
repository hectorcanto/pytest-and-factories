Parametrizing tests is a great way to generate multiple isolated tests without copy pasting each case

Naming tests is also an important side of parametrized tests.


Checkout [parametrized test samples](../../tests/unit/parametrized_tests)

In case you still want to make 1 test with several assertions per case, you can use a delayed assert
plugin to make all the assertions together, without breaking the test run in the first failure