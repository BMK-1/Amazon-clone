// This file contains the JavaScript code for client-side functionality.

document.addEventListener('DOMContentLoaded', function() {
    console.log('Shopping website loaded');

    // Example function to add a product to the cart
    function addToCart(productId) {
        console.log('Product added to cart:', productId);
        // Logic to add the product to the cart
    }

    // Example function to remove a product from the cart
    function removeFromCart(productId) {
        console.log('Product removed from cart:', productId);
        // Logic to remove the product from the cart
    }

    // Example event listener for add to cart buttons
    const addToCartButtons = document.querySelectorAll('.add-to-cart');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', function() {
            const productId = this.dataset.productId;
            addToCart(productId);
        });
    });
});