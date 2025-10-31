(function payflowApp(context) {
  const server = {
    _api: "", // localhost
    _headers: {
      "Content-Type": "application/json",
    },

    async createToken() {
      const response = await fetch(`${this._api}/api/create_link_token`, {
        method: "POST",
        headers: this._headers,
      });
      return response.json();
    },
  };

  function updateConnectionStatus(connected) {
    const statusIndicator = document.getElementById('statusIndicator');
    const statusText = document.getElementById('statusText');
    const connectBtn = document.getElementById('connectBtn');
    const welcomeSection = document.getElementById('welcomeSection');
    const dashboard = document.getElementById('dashboard');

    if (connected) {
      statusIndicator.classList.add('connected');
      statusText.textContent = 'Connected to ADP';
      connectBtn.style.display = 'none';
      welcomeSection.style.display = 'none';
      dashboard.classList.add('active');
    } else {
      statusIndicator.classList.remove('connected');
      statusText.textContent = 'Not Connected';
      connectBtn.style.display = 'block';
      welcomeSection.style.display = 'block';
      dashboard.classList.remove('active');
    }
  }

  async function startLink(event) {
    const button = event.target || {};
    button.disabled = true;

    try {
      const { link_token: token } = await server.createToken();

      const handler = Deck.create({
        token,
        onExit() {
          console.log("User exited");
          button.disabled = false;
        },
        onError(error) {
          console.error("Deck error:", error);
          alert("Connection error. Please try again.");
          button.disabled = false;
        },
        async onSuccess() {
          console.log("Connection successful!");
          // Wait a moment for the webhook to process
          setTimeout(() => {
            updateConnectionStatus(true);
          }, 1000);
        },
      });

      handler.open();
    } catch (error) {
      console.error("Failed to create link token:", error);
      alert("Failed to initialize connection. Please try again.");
      button.disabled = false;
    }
  }

  async function fetchPaymentMethods() {
    try {
      const response = await fetch('/api/fetch_payment_methods');
      const text = await response.text();

      // Show result in an alert (or you could create a modal)
      alert(text);
    } catch (error) {
      alert("Error fetching payment methods: " + error.message);
    }
  }

  context.startLink = startLink;
  context.fetchPaymentMethods = fetchPaymentMethods;
})(window);
