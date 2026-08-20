/* ==========================================
   TRADEX PRO - CORE JAVASCRIPT APPLICATION
   ========================================== */

// --- 1. MASTER COMPANY DATABASE ---
const COMPANIES = {
    "RELIANCE.NS": {
        name: "Reliance Industries Ltd",
        symbol: "RELIANCE.NS",
        sector: "Energy",
        price: 3025.40,
        changeP: 1.45,
        changeVal: 43.20,
        mcap: "₹20.45L Cr",
        pe: 28.5,
        pb: 2.4,
        roe: "14.2%",
        high52: 3217.90,
        low52: 2220.30,
        related: ["TATAMOTORS.NS", "ADANIENT.NS", "BHARTIARTL.NS"],
        news: [
            { title: "Reliance Retail expands quick-commerce footprint across 50 cities", type: "PROFIT", impact: "+2.1%" },
            { title: "Jio Financial Services posts robust quarterly revenue surge", type: "PROFIT", impact: "+1.8%" }
        ]
    },
    "TATAMOTORS.NS": {
        name: "Tata Motors Ltd",
        symbol: "TATAMOTORS.NS",
        sector: "Automobile",
        price: 995.80,
        changeP: 2.35,
        changeVal: 22.85,
        mcap: "₹3.65L Cr",
        pe: 18.2,
        pb: 4.1,
        roe: "22.5%",
        high52: 1179.05,
        low52: 593.50,
        related: ["RELIANCE.NS", "ADANIENT.NS", "TCS.NS"],
        news: [
            { title: "Jaguar Land Rover sales surge 18% in international markets", type: "PROFIT", impact: "+3.4%" },
            { title: "EV passenger vehicle market share reaches record high", type: "PROFIT", impact: "+1.5%" }
        ]
    },
    "ADANIENT.NS": {
        name: "Adani Enterprises Ltd",
        symbol: "ADANIENT.NS",
        sector: "Infrastructure",
        price: 3190.25,
        changeP: -0.85,
        changeVal: -27.30,
        mcap: "₹3.63L Cr",
        pe: 92.4,
        pb: 7.8,
        roe: "11.8%",
        high52: 3743.00,
        low52: 2142.00,
        related: ["ADANIPORTS.NS", "ADANIGREEN.NS", "LT.NS"],
        news: [
            { title: "Adani Airports records highest quarterly passenger traffic", type: "PROFIT", impact: "+1.2%" },
            { title: "Global copper refinery project enters operational phase", type: "PROFIT", impact: "+0.9%" }
        ]
    },
    "ADANIPORTS.NS": {
        name: "Adani Ports & SEZ Ltd",
        symbol: "ADANIPORTS.NS",
        sector: "Infrastructure",
        price: 1485.60,
        changeP: 1.95,
        changeVal: 28.40,
        mcap: "₹3.20L Cr",
        pe: 34.1,
        pb: 5.2,
        roe: "17.4%",
        high52: 1607.95,
        low52: 754.50,
        related: ["ADANIENT.NS", "ADANIGREEN.NS", "LT.NS"],
        news: [
            { title: "Cargo volume handled crosses milestone 400 MMT ahead of schedule", type: "PROFIT", impact: "+2.8%" }
        ]
    },
    "ADANIGREEN.NS": {
        name: "Adani Green Energy Ltd",
        symbol: "ADANIGREEN.NS",
        sector: "Energy",
        price: 1780.10,
        changeP: -1.20,
        changeVal: -21.60,
        mcap: "₹2.82L Cr",
        pe: 165.0,
        pb: 24.1,
        roe: "15.0%",
        high52: 2174.00,
        low52: 860.00,
        related: ["ADANIENT.NS", "ADANIPORTS.NS", "RELIANCE.NS"],
        news: [
            { title: "Khavda Renewable Energy Park commissions additional 1,000 MW capacity", type: "PROFIT", impact: "+2.0%" }
        ]
    },
    "INFY.NS": {
        name: "Infosys Ltd",
        symbol: "INFY.NS",
        sector: "IT",
        price: 1845.30,
        changeP: 0.65,
        changeVal: 11.90,
        mcap: "₹7.65L Cr",
        pe: 29.1,
        pb: 8.5,
        roe: "31.2%",
        high52: 1958.00,
        low52: 1355.00,
        related: ["TCS.NS", "WIPRO.NS", "HDFCBANK.NS"],
        news: [
            { title: "Infosys wins multi-billion dollar AI transformation deal with European bank", type: "PROFIT", impact: "+2.5%" }
        ]
    },
    "TCS.NS": {
        name: "Tata Consultancy Services",
        symbol: "TCS.NS",
        sector: "IT",
        price: 4350.00,
        changeP: 1.10,
        changeVal: 47.30,
        mcap: "₹15.74L Cr",
        pe: 33.4,
        pb: 12.8,
        roe: "49.5%",
        high52: 4585.90,
        low52: 3313.00,
        related: ["INFY.NS", "WIPRO.NS", "TATAMOTORS.NS"],
        news: [
            { title: "TCS announces strategic partnership for enterprise cloud migration", type: "PROFIT", impact: "+1.1%" }
        ]
    },
    "HDFCBANK.NS": {
        name: "HDFC Bank Ltd",
        symbol: "HDFCBANK.NS",
        sector: "Banking",
        price: 1640.75,
        changeP: -0.40,
        changeVal: -6.55,
        mcap: "₹12.48L Cr",
        pe: 19.8,
        pb: 2.8,
        roe: "16.8%",
        high52: 1794.00,
        low52: 1363.05,
        related: ["ICICIBANK.NS", "SBIN.NS", "RELIANCE.NS"],
        news: [
            { title: "Deposit growth accelerates in Q2, net interest margins stabilize", type: "PROFIT", impact: "+0.8%" }
        ]
    },
    "ICICIBANK.NS": {
        name: "ICICI Bank Ltd",
        symbol: "ICICIBANK.NS",
        sector: "Banking",
        price: 1195.20,
        changeP: 1.75,
        changeVal: 20.55,
        mcap: "₹8.41L Cr",
        pe: 18.5,
        pb: 3.2,
        roe: "18.9%",
        high52: 1257.90,
        low52: 888.00,
        related: ["HDFCBANK.NS", "SBIN.NS", "ITC.NS"],
        news: [
            { title: "Asset quality improves with gross NPA dropping to multi-year low", type: "PROFIT", impact: "+2.2%" }
        ]
    },
    "BHARTIARTL.NS": {
        name: "Bharti Airtel Ltd",
        symbol: "BHARTIARTL.NS",
        sector: "FMCG",
        price: 1490.50,
        changeP: 2.10,
        changeVal: 30.65,
        mcap: "₹8.82L Cr",
        pe: 56.0,
        pb: 9.1,
        roe: "19.4%",
        high52: 1572.00,
        low52: 845.00,
        related: ["RELIANCE.NS", "TCS.NS", "ITC.NS"],
        news: [
            { title: "ARPU climbs following mobile tariff revision across telecom circles", type: "PROFIT", impact: "+3.1%" }
        ]
    },
    "ITC.NS": {
        name: "ITC Limited",
        symbol: "ITC.NS",
        sector: "FMCG",
        price: 498.40,
        changeP: -0.15,
        changeVal: -0.75,
        mcap: "₹6.22L Cr",
        pe: 29.8,
        pb: 8.1,
        roe: "28.3%",
        high52: 528.50,
        low52: 399.30,
        related: ["BHARTIARTL.NS", "ICICIBANK.NS", "SBIN.NS"],
        news: [
            { title: "FMCG non-cigarette business posts double digit revenue growth", type: "PROFIT", impact: "+1.4%" }
        ]
    },
    "ZOMATO.NS": {
        name: "Zomato Limited",
        symbol: "ZOMATO.NS",
        sector: "FMCG",
        price: 264.30,
        changeP: 3.80,
        changeVal: 9.68,
        mcap: "₹2.33L Cr",
        pe: 120.5,
        pb: 11.2,
        roe: "9.4%",
        high52: 298.20,
        low52: 88.00,
        related: ["TATAMOTORS.NS", "INFY.NS", "RELIANCE.NS"],
        news: [
            { title: "Blinkit quick commerce gross order value triples year-on-year", type: "PROFIT", impact: "+4.9%" }
        ]
    }
};

// --- 2. GLOBAL STATE ---
let STATE = {
    authenticated: false,
    userEmail: "",
    walletBalance: 500000.00,
    currentTab: "home",
    selectedSymbol: "RELIANCE.NS",
    chartType: "candlestick",
    timeframe: "1D",
    productType: "CNC",
    watchlist: ["RELIANCE.NS", "TATAMOTORS.NS", "INFY.NS", "ADANIENT.NS", "ADANIPORTS.NS", "ADANIGREEN.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS"],
    holdings: [
        { symbol: "RELIANCE.NS", name: "Reliance Industries Ltd", qty: 15, avgPrice: 2980.50 },
        { symbol: "TATAMOTORS.NS", name: "Tata Motors Ltd", qty: 40, avgPrice: 975.00 },
        { symbol: "INFY.NS", name: "Infosys Ltd", qty: 20, avgPrice: 1810.00 }
    ],
    positions: [
        { symbol: "ADANIENT.NS", name: "Adani Enterprises Ltd", qty: 10, avgPrice: 3150.00, type: "MIS" }
    ],
    orders: [
        { id: "ORD-9101", time: "2026-08-20 09:45:12", symbol: "RELIANCE.NS", type: "BUY", qty: 15, price: 2980.50, status: "EXECUTED" },
        { id: "ORD-9102", time: "2026-08-20 10:15:40", symbol: "TATAMOTORS.NS", type: "BUY", qty: 40, price: 975.00, status: "EXECUTED" },
        { id: "ORD-9103", time: "2026-08-20 11:30:05", symbol: "INFY.NS", type: "BUY", qty: 20, price: 1810.00, status: "EXECUTED" }
    ]
};

let chartInstance = null;

// --- 3. AUTHENTICATION & LOGIN ---
function handleLogin(e) {
    e.preventDefault();
    const email = document.getElementById("loginEmail").value;
    if (email) {
        STATE.authenticated = true;
        STATE.userEmail = email;
        document.getElementById("loginScreen").classList.add("hidden");
        document.getElementById("appContainer").classList.remove("hidden");
        initApp();
        showToast("🚀 Logged in successfully into TradeX!");
    }
}

function handleDemoLogin() {
    STATE.authenticated = true;
    STATE.userEmail = "demo.investor@gmail.com";
    document.getElementById("loginScreen").classList.add("hidden");
    document.getElementById("appContainer").classList.remove("hidden");
    initApp();
    showToast("⚡ Quick Demo Login Successful!");
}

function handleLogout() {
    STATE.authenticated = false;
    document.getElementById("loginScreen").classList.remove("hidden");
    document.getElementById("appContainer").classList.add("hidden");
}

// --- 4. INITIALIZATION & NAVIGATION ---
function initApp() {
    updateHeaderStats();
    renderHomeView();
    renderWatchlistView();
    renderOrdersView();
    renderPositionsView();
    renderHoldingsView();
}

function navigateTo(tabName) {
    STATE.currentTab = tabName;

    // Update Header Active Class
    document.querySelectorAll(".nav-item").forEach(el => {
        el.classList.toggle("active", el.dataset.tab === tabName);
    });
    document.querySelectorAll(".b-nav-item").forEach(el => {
        el.classList.toggle("active", el.dataset.tab === tabName);
    });

    // Hide all view sections
    document.querySelectorAll(".view-section").forEach(sec => sec.classList.add("hidden"));

    // Show target section
    if (tabName === "home") document.getElementById("viewHome").classList.remove("hidden");
    else if (tabName === "lists") document.getElementById("viewLists").classList.remove("hidden");
    else if (tabName === "orders") document.getElementById("viewOrders").classList.remove("hidden");
    else if (tabName === "positions") document.getElementById("viewPositions").classList.remove("hidden");
    else if (tabName === "holdings") document.getElementById("viewHoldings").classList.remove("hidden");
    else if (tabName === "detail") document.getElementById("viewDetail").classList.remove("hidden");
}

function openCompanyDetail(symbol) {
    STATE.selectedSymbol = symbol;
    navigateTo("detail");
    renderCompanyDetailScreen();
}

// --- 5. RENDER HOME VIEW ---
function renderHomeView() {
    const grid = document.getElementById("companyGrid");
    grid.innerHTML = "";

    const sorted = Object.values(COMPANIES).sort((a, b) => b.changeP - a.changeP);
    
    // Top Gainers & Losers
    const gainersList = document.getElementById("topGainersList");
    gainersList.innerHTML = sorted.slice(0, 3).map(c => `
        <div class="mini-stock-item" onclick="openCompanyDetail('${c.symbol}')">
            <div><b>${c.name}</b> <span style="font-size:12px; color:#90a4ae;">(${c.symbol})</span></div>
            <div><b>₹${c.price.toFixed(2)}</b> <span class="pos">+${c.changeP}%</span></div>
        </div>
    `).join("");

    const losersList = document.getElementById("topLosersList");
    losersList.innerHTML = sorted.slice(-3).reverse().map(c => `
        <div class="mini-stock-item" onclick="openCompanyDetail('${c.symbol}')">
            <div><b>${c.name}</b> <span style="font-size:12px; color:#90a4ae;">(${c.symbol})</span></div>
            <div><b>₹${c.price.toFixed(2)}</b> <span class="neg">${c.changeP}%</span></div>
        </div>
    `).join("");

    // All Companies Cards Grid
    filterCompanies();
}

function filterCompanies() {
    const query = document.getElementById("searchInput").value.toLowerCase();
    const sector = document.getElementById("sectorFilter").value;
    const grid = document.getElementById("companyGrid");
    grid.innerHTML = "";

    Object.values(COMPANIES).forEach(c => {
        const matchesQuery = c.name.toLowerCase().includes(query) || c.symbol.toLowerCase().includes(query);
        const matchesSector = sector === "ALL" || c.sector === sector;

        if (matchesQuery && matchesSector) {
            const card = document.createElement("div");
            card.className = "stock-card";
            card.onclick = () => openCompanyDetail(c.symbol);
            card.innerHTML = `
                <div class="stock-card-top">
                    <div>
                        <h3 style="font-size:16px;">${c.name}</h3>
                        <span style="font-size:12px; color:#90a4ae;">${c.symbol} • ${c.sector}</span>
                    </div>
                    <span style="font-size:20px;">${c.changeP >= 0 ? '🟢' : '🔴'}</span>
                </div>
                <div class="stock-card-bottom">
                    <div>
                        <span style="font-size:11px; color:#90a4ae;">LTP Price</span><br>
                        <b style="font-size:18px;">₹${c.price.toFixed(2)}</b>
                    </div>
                    <div style="text-align:right;">
                        <span style="font-size:11px; color:#90a4ae;">24h Change</span><br>
                        <span class="${c.changeP >= 0 ? 'pos' : 'neg'}" style="font-size:16px; font-weight:700;">
                            ${c.changeP >= 0 ? '+' : ''}${c.changeP}%
                        </span>
                    </div>
                </div>
            `;
            grid.appendChild(card);
        }
    });
}

// --- 6. RENDER WATCHLIST VIEW ---
function renderWatchlistView() {
    const tbody = document.getElementById("watchlistTableBody");
    tbody.innerHTML = "";

    // Populate Add Select
    const select = document.getElementById("addWatchlistSelect");
    select.innerHTML = Object.keys(COMPANIES)
        .filter(k => !STATE.watchlist.includes(k))
        .map(k => `<option value="${k}">${COMPANIES[k].name} (${k})</option>`).join("");

    STATE.watchlist.forEach(sym => {
        const c = COMPANIES[sym];
        if (c) {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td><b>${c.symbol}</b></td>
                <td>${c.name}</td>
                <td>${c.sector}</td>
                <td><b>₹${c.price.toFixed(2)}</b></td>
                <td class="${c.changeP >= 0 ? 'pos' : 'neg'}">${c.changeP >= 0 ? '+' : ''}${c.changeP}%</td>
                <td>${c.mcap}</td>
                <td>
                    <button class="btn btn-sm btn-outline" onclick="openCompanyDetail('${c.symbol}')">📈 Trade</button>
                    <button class="btn btn-sm btn-secondary" onclick="removeFromWatchlist('${c.symbol}')">❌</button>
                </td>
            `;
            tbody.appendChild(tr);
        }
    });
}

function addSelectedToWatchlist() {
    const select = document.getElementById("addWatchlistSelect");
    if (select.value) {
        STATE.watchlist.push(select.value);
        renderWatchlistView();
        showToast(`Added ${select.value} to Watchlist!`);
    }
}

function removeFromWatchlist(sym) {
    STATE.watchlist = STATE.watchlist.filter(s => s !== sym);
    renderWatchlistView();
    showToast(`Removed ${sym} from Watchlist`);
}

// --- 7. RENDER ORDERS, POSITIONS & HOLDINGS ---
function renderOrdersView() {
    const tbody = document.getElementById("ordersTableBody");
    tbody.innerHTML = STATE.orders.map(o => `
        <tr>
            <td><b>${o.id}</b></td>
            <td>${o.time}</td>
            <td>${o.symbol}</td>
            <td><span class="${o.type === 'BUY' ? 'pos' : 'neg'}" style="font-weight:700;">${o.type}</span></td>
            <td>${o.qty}</td>
            <td>₹${o.price.toFixed(2)}</td>
            <td><b>₹${(o.qty * o.price).toFixed(2)}</b></td>
            <td><span class="badge">${o.status}</span></td>
        </tr>
    `).join("");
}

function renderPositionsView() {
    const tbody = document.getElementById("positionsTableBody");
    tbody.innerHTML = STATE.positions.map(p => {
        const c = COMPANIES[p.symbol] || { price: p.avgPrice };
        const pnl = (c.price - p.avgPrice) * p.qty;
        return `
            <tr>
                <td><b>${p.symbol}</b></td>
                <td>${p.name}</td>
                <td><span class="badge">${p.type}</span></td>
                <td>${p.qty}</td>
                <td>₹${p.avgPrice.toFixed(2)}</td>
                <td>₹${c.price.toFixed(2)}</td>
                <td class="${pnl >= 0 ? 'pos' : 'neg'}"><b>${pnl >= 0 ? '+' : ''}₹${pnl.toFixed(2)}</b></td>
                <td><button class="btn btn-sm btn-secondary" onclick="closePosition('${p.symbol}')">Square Off</button></td>
            </tr>
        `;
    }).join("");
}

function renderHoldingsView() {
    const tbody = document.getElementById("holdingsTableBody");
    let totalInvested = 0;
    let totalCurrent = 0;

    tbody.innerHTML = STATE.holdings.map(h => {
        const c = COMPANIES[h.symbol] || { price: h.avgPrice };
        const inv = h.qty * h.avgPrice;
        const cur = h.qty * c.price;
        const pnl = cur - inv;
        const pnlPct = (pnl / inv) * 100;

        totalInvested += inv;
        totalCurrent += cur;

        return `
            <tr>
                <td><b>${h.symbol}</b></td>
                <td>${h.name}</td>
                <td>${h.qty}</td>
                <td>₹${h.avgPrice.toFixed(2)}</td>
                <td>₹${c.price.toFixed(2)}</td>
                <td>₹${inv.toFixed(2)}</td>
                <td>₹${cur.toFixed(2)}</td>
                <td class="${pnl >= 0 ? 'pos' : 'neg'}"><b>${pnl >= 0 ? '+' : ''}₹${pnl.toFixed(2)}</b></td>
                <td class="${pnlPct >= 0 ? 'pos' : 'neg'}">${pnlPct >= 0 ? '+' : ''}${pnlPct.toFixed(2)}%</td>
            </tr>
        `;
    }).join("");

    const totalPnl = totalCurrent - totalInvested;
    document.getElementById("holdingsInvested").innerText = `₹${totalInvested.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
    document.getElementById("holdingsCurrent").innerText = `₹${totalCurrent.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
    const pnlEl = document.getElementById("holdingsPnl");
    pnlEl.innerText = `${totalPnl >= 0 ? '+' : ''}₹${totalPnl.toFixed(2)}`;
    pnlEl.className = `m-val ${totalPnl >= 0 ? 'pos' : 'neg'}`;
}

// --- 8. RENDER COMPANY DETAIL & CHART ENGINE ---
function renderCompanyDetailScreen() {
    const c = COMPANIES[STATE.selectedSymbol];
    if (!c) return;

    document.getElementById("cdName").innerText = c.name;
    document.getElementById("cdSymbol").innerText = c.symbol;
    document.getElementById("cdSector").innerText = c.sector;
    document.getElementById("cdPrice").innerText = `₹${c.price.toFixed(2)}`;
    
    const changeEl = document.getElementById("cdChange");
    changeEl.innerText = `${c.changeP >= 0 ? '+' : ''}${c.changeP}% (+₹${c.changeVal.toFixed(2)})`;
    changeEl.className = `price-change ${c.changeP >= 0 ? 'pos' : 'neg'}`;

    // Fundamentals
    document.getElementById("fMcap").innerText = c.mcap;
    document.getElementById("fPe").innerText = c.pe;
    document.getElementById("fPb").innerText = c.pb;
    document.getElementById("fRoe").innerText = c.roe;
    document.getElementById("fHigh").innerText = `₹${c.high52.toFixed(2)}`;
    document.getElementById("fLow").innerText = `₹${c.low52.toFixed(2)}`;

    // Order Depth
    renderOrderDepth(c.price);

    // Related Companies
    const relatedGrid = document.getElementById("relatedCompaniesGrid");
    relatedGrid.innerHTML = c.related.map(rSym => {
        const rc = COMPANIES[rSym];
        return rc ? `
            <div class="related-item" onclick="openCompanyDetail('${rc.symbol}')">
                <b>${rc.symbol}</b><br>
                <span style="font-size:12px;">₹${rc.price.toFixed(2)}</span>
                <span class="${rc.changeP >= 0 ? 'pos' : 'neg'}" style="font-size:11px; margin-left:4px;">${rc.changeP}%</span>
            </div>
        ` : '';
    }).join("");

    // News
    const newsList = document.getElementById("newsFeedList");
    newsList.innerHTML = c.news.map(n => `
        <div class="news-item">
            <span class="pro-tag" style="background:${n.type === 'PROFIT' ? '#00e676' : '#ff1744'}">${n.type} IMPACT (${n.impact})</span>
            <p style="margin-top:6px; font-weight:600; font-size:13px;">${n.title}</p>
        </div>
    `).join("");

    // Trade Terminal Price Setup
    document.getElementById("termSinglePrice").innerText = `₹${c.price.toFixed(2)}`;
    calculateTradeTotal();

    // Render Canvas Financial Chart
    renderFinancialChart(c);
}

function renderOrderDepth(price) {
    const bidsBody = document.querySelector("#bidsTable tbody");
    const asksBody = document.querySelector("#asksTable tbody");

    let bidsHTML = "";
    let asksHTML = "";

    for (let i = 1; i <= 5; i++) {
        const bidP = (price * (1 - i * 0.0008)).toFixed(2);
        const askP = (price * (1 + i * 0.0008)).toFixed(2);
        const qtyB = Math.floor(Math.random() * 500 + 50);
        const qtyA = Math.floor(Math.random() * 500 + 50);

        bidsHTML += `<tr><td>${Math.floor(Math.random() * 5 + 1)}</td><td>${qtyB}</td><td class="pos">₹${bidP}</td></tr>`;
        asksHTML += `<tr><td class="neg">₹${askP}</td><td>${qtyA}</td><td>${Math.floor(Math.random() * 5 + 1)}</td></tr>`;
    }

    bidsBody.innerHTML = bidsHTML;
    asksBody.innerHTML = asksHTML;
}

// FINANCIAL CANVAS CHART DRAWING
function renderFinancialChart(comp) {
    const ctx = document.getElementById("financialChartCanvas").getContext("2d");
    if (chartInstance) chartInstance.destroy();

    // Generate dynamic chart data based on timeframe & chart type
    const pointsCount = STATE.timeframe === '1h' ? 20 : STATE.timeframe === '1D' ? 40 : 80;
    const labels = [];
    const prices = [];
    let current = comp.price * 0.95;

    for (let i = 0; i < pointsCount; i++) {
        labels.push(`T-${pointsCount - i}`);
        current += (Math.random() - 0.48) * (comp.price * 0.015);
        prices.push(parseFloat(current.toFixed(2)));
    }
    prices[prices.length - 1] = comp.price;

    const isGreen = comp.changeP >= 0;
    const mainColor = isGreen ? '#00e676' : '#ff1744';

    let datasetConfig = {
        label: `${comp.symbol} Price`,
        data: prices,
        borderColor: mainColor,
        borderWidth: 2,
        tension: 0.2
    };

    if (STATE.chartType === 'area') {
        datasetConfig.fill = true;
        datasetConfig.backgroundColor = isGreen ? 'rgba(0, 230, 118, 0.15)' : 'rgba(255, 23, 68, 0.15)';
    }

    chartInstance = new Chart(ctx, {
        type: STATE.chartType === 'bar' ? 'bar' : 'line',
        data: {
            labels: labels,
            datasets: [datasetConfig]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                x: { grid: { color: '#1e222d' }, ticks: { color: '#90a4ae' } },
                y: { grid: { color: '#1e222d' }, ticks: { color: '#90a4ae' } }
            }
        }
    });
}

function setChartType(type, btn) {
    STATE.chartType = type;
    document.querySelectorAll(".btn-toggle").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    renderFinancialChart(COMPANIES[STATE.selectedSymbol]);
}

function setTimeframe(tf, btn) {
    STATE.timeframe = tf;
    document.querySelectorAll(".tf-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    renderFinancialChart(COMPANIES[STATE.selectedSymbol]);
}

function setProductType(type, btn) {
    STATE.productType = type;
    document.querySelectorAll(".sub-tab").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
}

// --- 9. TRADE CALCULATION & EXECUTION ---
function calculateTradeTotal() {
    const qty = parseInt(document.getElementById("tradeQtyInput").value) || 1;
    const c = COMPANIES[STATE.selectedSymbol];
    const total = qty * c.price;

    document.getElementById("termTotalCost").innerText = `₹${total.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
    document.getElementById("termWallet").innerText = `₹${STATE.walletBalance.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
}

function executeTrade(actionType) {
    const qty = parseInt(document.getElementById("tradeQtyInput").value) || 1;
    const c = COMPANIES[STATE.selectedSymbol];
    const totalCost = qty * c.price;

    if (actionType === "BUY") {
        if (STATE.walletBalance >= totalCost) {
            STATE.walletBalance -= totalCost;

            // Add Order
            STATE.orders.unshift({
                id: `ORD-${Math.floor(1000 + Math.random() * 9000)}`,
                time: new Date().toISOString().replace('T', ' ').substring(0, 19),
                symbol: c.symbol,
                type: "BUY",
                qty: qty,
                price: c.price,
                status: "EXECUTED"
            });

            // Update Holdings / Positions
            if (STATE.productType === "CNC") {
                const existing = STATE.holdings.find(h => h.symbol === c.symbol);
                if (existing) {
                    const totalQty = existing.qty + qty;
                    existing.avgPrice = ((existing.qty * existing.avgPrice) + totalCost) / totalQty;
                    existing.qty = totalQty;
                } else {
                    STATE.holdings.push({ symbol: c.symbol, name: c.name, qty: qty, avgPrice: c.price });
                }
            } else {
                STATE.positions.push({ symbol: c.symbol, name: c.name, qty: qty, avgPrice: c.price, type: "MIS" });
            }

            updateHeaderStats();
            renderHoldingsView();
            renderOrdersView();
            renderPositionsView();
            calculateTradeTotal();
            showToast(`🟢 Bought ${qty} shares of ${c.symbol} for ₹${totalCost.toFixed(2)}!`);
        } else {
            showToast("❌ Insufficient Wallet Balance! Click 'Add Funds' to deposit.", "neg");
        }
    } else if (actionType === "SELL") {
        const holding = STATE.holdings.find(h => h.symbol === c.symbol);
        if (holding && holding.qty >= qty) {
            STATE.walletBalance += totalCost;
            holding.qty -= qty;
            if (holding.qty === 0) {
                STATE.holdings = STATE.holdings.filter(h => h.symbol !== c.symbol);
            }

            STATE.orders.unshift({
                id: `ORD-${Math.floor(1000 + Math.random() * 9000)}`,
                time: new Date().toISOString().replace('T', ' ').substring(0, 19),
                symbol: c.symbol,
                type: "SELL",
                qty: qty,
                price: c.price,
                status: "EXECUTED"
            });

            updateHeaderStats();
            renderHoldingsView();
            renderOrdersView();
            calculateTradeTotal();
            showToast(`🔴 Sold ${qty} shares of ${c.symbol} for ₹${totalCost.toFixed(2)}!`);
        } else {
            showToast("❌ You do not hold enough shares of this stock to sell!", "neg");
        }
    }
}

// --- 10. WALLET & FUNDS MANAGEMENT ---
function updateHeaderStats() {
    document.getElementById("headerWallet").innerText = `₹${STATE.walletBalance.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
}

function openAddFundsModal() {
    document.getElementById("addFundsModal").classList.remove("hidden");
}

function closeAddFundsModal() {
    document.getElementById("addFundsModal").classList.add("hidden");
}

function setFundInput(amt) {
    document.getElementById("customFundInput").value = amt;
}

function confirmAddFunds() {
    const amt = parseFloat(document.getElementById("customFundInput").value) || 0;
    if (amt > 0) {
        STATE.walletBalance += amt;
        updateHeaderStats();
        closeAddFundsModal();
        showToast(`💵 Deposit of ₹${amt.toLocaleString('en-IN')} successful!`);
    }
}

// --- 11. TOAST NOTIFICATIONS ---
function showToast(message) {
    const container = document.getElementById("toastContainer");
    const toast = document.createElement("div");
    toast.className = "toast";
    toast.innerText = message;
    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3500);
}
