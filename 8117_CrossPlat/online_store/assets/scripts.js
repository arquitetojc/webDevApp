/*
 * Student Name: Jose-Claudio Oliveira
 * Student ID: 041 008 759
 * Course: CST8117 - Cross-Platform Web Design
 * Semester: Fall/2026
 * Assignment: Online Store
 * Date Submitted: 11/Nov/2026
 */

/* source code ... Inspired in WordPress */

class Header extends HTMLElement {
    connectedCallback() {
        this.innerHTML = `
        <header>
          <div class="top-header">
            <!-- Accessibility WCAG 2.4.1 (Bypass Blocks, Level A) -->
            <a href="#main-content" class="skip-link">Skip to Content</a>
            <!-- source: https://www.w3schools.com/accessibility/accessibility_skip_links.php -->
            
            <!-- Hamburger - Modile-only-->
            <!-- icons from icons8.com under CDN77 free licence -->
            <a href="javascript:void(0);" class="hamburger" onclick="hamburger()">
                <img class="hamburger-icon" 
                    src="https://img.icons8.com/plasticine/100/menu.png" 
                    alt="menu"/>
            </a>    
            <!-- Page title -->
            <div class="page-title">
                <div class="brand">
                  <a href="index.html">
                    <img class="small-icon" src="img/square_logo.png" alt="capybara"/>
                    <h1>Capybara Store</h1>
                  </a>
                </div>
                <h4>Your Online Peace of Mind Store</h4>
            </div>
            <!-- main-nav navigation bar  -->
            <nav class="main-nav">
                
                <!-- the search bar-->
                <input class="search-bar" type="search" placeholder=" 🔎" id="search">
                
                <!-- icons from icons8.com under CDN77 free licence -->
                <a href="cart.html" class="cart-icon">
                  <img class="nav-icon"
                     src="https://img.icons8.com/clouds/100/shopping-cart.png"
                     alt="shopping-cart"
                     title="Cart"/>
                </a>
              
            </nav>
          </div>
        </header>
        `;
    }
}
customElements.define('same-header', Header);

class Footer extends HTMLElement {
    connectedCallback() {
        this.innerHTML = `
<!-- footer section -->
  <footer>
    <div class="footer-columns">
      <div class="footer-nav" id="cheeseburger">
        <h2>Sitemap</h2>
        <nav>
            <ul>
              <li><a href="products.html">Products</a></li>
              <li><a href="cart.html">Cart</a></li>
              <li><a href="about-us.html">About-us</a></li>
              <li><a href="contact-us.html">Contact-us</a></li>
              <li><a href="privacy.html">Privacy Policy</a></li>
              <li><a href="terms.html">Terms & Conditions</a></li>
            </ul>
        </nav>
      </div>
      <div class="footer-social">
      <h2>Social Media</h2>
        <ul>
            <li><a href="https://www.facebook.com" target="_blank">Facebook</a></li>
            <li><a href="#">Twitter</a></li>
            <li><a href="#">Instagram</a></li>
            <li><a href="#">YouTube</a></li>
            <li><a href="#">TikTok</a></li>
            <li><a href="#">Discord</a></li>
        </ul>
      </div>
      <div>
          <address>

             <a href="about-us.html">
                <img class="small-icon"
                     src="https://img.icons8.com/clouds/100/shop.png"
                     alt="shop"
                     title="About Us"/>
                <p>Proudly Canadian</p>
                <img class="small-icon" src="https://img.icons8.com/stickers/60/canada.png" alt="canada"/>
            </a>
            <!-- read and develop land acknowledgement for the Algonquin people -->
            <p>Land Acknowledgement Statement</p>
            <img class="small-icon" src="https://img.icons8.com/color/48/place-marker--v1.png" alt="place-marker--v1"/>
            <p> 160 Elgin Street, Ottawa</p>
            <p>📞 Call us: +1 613 555 1111</p>
          </address>
      </div>
    </div>
    <p class="footer-copy">&copy; 2026 Capybara Store. All rights reserved.</p>
  </footer>
        `;
    }
}
customElements.define('same-footer', Footer);

// Hamburger menu
// From https://www.w3schools.com/howto/howto_js_mobile_navbar.asp
function hamburger() {
  var x = document.getElementById("cheeseburger");
  if (x.style.display === "block") {
    x.style.display = "none";
  } else {
    x.style.display = "block";
  }
}