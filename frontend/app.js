// Replace this with the backend VM private IP during Azure deployment.
const API_BASE = "http://BACKEND_PRIVATE_IP:5000/api";

let products = [];
let cart = [];

const money = value => "$" + Number(value).toFixed(2);

async function loadProducts() {
  const status = document.getElementById("api-status");
  try {
    const response = await fetch(`${API_BASE}/products`);
    if (!response.ok) throw new Error("API returned " + response.status);
    products = await response.json();
    status.textContent = "Store connected";
    status.style.color = "#147a45";
    renderProducts();
  } catch (error) {
    status.textContent = "Store connection unavailable";
    document.getElementById("product-grid").innerHTML =
      `<p>Could not connect to the store API. Check the backend address and network rules.</p>`;
    console.error(error);
  }
}

function renderProducts() {
  const grid = document.getElementById("product-grid");
  grid.innerHTML = products.map((p, index) => `
    <article class="product">
      <div class="product-art">${["CC","♫","H₂O","✦"][index % 4]}</div>
      <h3>${escapeHtml(p.name)}</h3>
      <p>${escapeHtml(p.description)}</p>
      <div class="product-bottom">
        <span class="price">${money(p.price)}</span>
        <button class="add" data-id="${p.id}" ${p.stock < 1 ? "disabled" : ""}>Add to cart</button>
      </div>
      <small>${p.stock} in stock</small>
    </article>`).join("");
  grid.querySelectorAll(".add").forEach(button => {
    button.addEventListener("click", () => addToCart(Number(button.dataset.id)));
  });
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

function addToCart(id) {
  const existing = cart.find(item => item.product_id === id);
  if (existing) existing.quantity += 1;
  else cart.push({product_id:id, quantity:1});
  renderCart();
}

function renderCart() {
  const container = document.getElementById("cart-items");
  const count = cart.reduce((sum, item) => sum + item.quantity, 0);
  document.getElementById("cart-count").textContent = count;
  let total = 0;
  if (!cart.length) container.textContent = "Your cart is empty.";
  else {
    container.innerHTML = cart.map(item => {
      const p = products.find(product => product.id === item.product_id);
      total += p.price * item.quantity;
      return `<div class="cart-row"><span>${escapeHtml(p.name)} × ${item.quantity}</span><strong>${money(p.price * item.quantity)}</strong></div>`;
    }).join("");
  }
  document.getElementById("cart-total").textContent = money(total);
}

document.getElementById("checkout-form").addEventListener("submit", async event => {
  event.preventDefault();
  const message = document.getElementById("checkout-message");
  if (!cart.length) { message.textContent = "Add a product before placing an order."; return; }
  const payload = {
    customer_name: document.getElementById("customer-name").value.trim(),
    customer_email: document.getElementById("customer-email").value.trim(),
    items: cart
  };
  try {
    const response = await fetch(`${API_BASE}/orders`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Order failed");
    message.textContent = `Order #${result.order_id} placed. Total: ${money(result.total)}.`;
    cart = [];
    renderCart();
    await loadProducts();
  } catch (error) {
    message.textContent = error.message;
  }
});

loadProducts();
