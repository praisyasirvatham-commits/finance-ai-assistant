"""
Additional RAG Data for Finance Education Agent
SEC Investor.gov guidance and Modern Portfolio Theory content
"""

import asyncio
import sys
import os
from education_agent import EducationAgent, Document

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# SEC Investor.gov Sample Content
SEC_CONTENT = [
    {
        "title": "Investor Bulletin: Mutual Fund Fees and Expenses",
        "content": """Investor Bulletin: Mutual Fund Fees and Expenses

Mutual funds charge fees and expenses that can significantly impact your investment returns over time. Understanding these costs is crucial for making informed investment decisions.

Types of Mutual Fund Fees:
1. Management Fees: Paid to fund managers for managing the fund's portfolio
2. 12b-1 Fees: Used for marketing and distribution expenses
3. Transaction Costs: Costs associated with buying and selling securities
4. Account Fees: Charges for maintaining your investment account

Expense Ratio:
The expense ratio represents the percentage of fund assets deducted for fund expenses. A 1% expense ratio means $1 is deducted for every $100 invested annually.

Impact on Returns:
Even small differences in expense ratios can compound significantly over time. For example, a 1% difference in fees can reduce your retirement savings by tens of thousands of dollars over 30 years.

How to Evaluate Fees:
- Compare expense ratios of similar funds
- Consider the fund's performance relative to its fees
- Look for low-cost index funds as alternatives
- Read the fund's prospectus for complete fee information

Regulatory Protection:
The SEC requires mutual funds to disclose all fees and expenses in their prospectus. This transparency helps investors make informed decisions and compare different investment options.""",
        "topic": "mutual_funds",
        "difficulty": "beginner",
        "url": "https://www.sec.gov/investor/bulletins/mutualfund-fees"
    },
    {
        "title": "Investor Bulletin: Exchange-Traded Funds (ETFs)",
        "content": """Investor Bulletin: Exchange-Traded Funds (ETFs)

Exchange-Traded Funds (ETFs) are investment companies that offer investors a way to pool their money in a fund that invests in stocks, bonds, or other assets. ETFs are traded on stock exchanges, similar to individual stocks.

Key Characteristics of ETFs:
- Traded throughout the day like stocks
- Typically track an index, sector, commodity, or other asset
- Generally have lower expense ratios than mutual funds
- Offer diversification with a single investment
- Provide tax efficiency through lower capital gains distributions

Types of ETFs:
1. Index ETFs: Track market indices like the S&P 500
2. Sector ETFs: Focus on specific industries like technology or healthcare
3. International ETFs: Invest in foreign markets
4. Bond ETFs: Invest in various types of bonds
5. Commodity ETFs: Track prices of commodities like gold or oil

Advantages of ETFs:
- Lower costs compared to actively managed funds
- Trading flexibility during market hours
- Tax efficiency
- Transparency in holdings
- Access to diverse markets and strategies

Risks and Considerations:
- Market risk: Subject to market fluctuations
- Tracking error: May not perfectly track the underlying index
- Trading costs: Brokerage commissions apply
- Liquidity risk: Some ETFs may have low trading volume
- Concentration risk: Some ETFs may be heavily concentrated in specific sectors

Regulatory Oversight:
ETFs are regulated by the SEC and must comply with the Investment Company Act of 1940. They are required to provide investors with a prospectus and regular updates on performance and holdings.""",
        "topic": "etfs",
        "difficulty": "intermediate", 
        "url": "https://www.sec.gov/investor/bulletins/etfs"
    },
    {
        "title": "Investor Bulletin: Asset Allocation",
        "content": """Investor Bulletin: Asset Allocation

Asset allocation is the process of dividing your investment portfolio among different asset classes such as stocks, bonds, and cash. This strategy helps manage risk while potentially improving returns.

Principles of Asset Allocation:
1. Diversification: Spread investments across different asset classes
2. Risk Management: Balance risk and return based on your goals
3. Time Horizon: Consider how long you have until you need the money
4. Rebalancing: Periodically adjust your portfolio back to target allocations

Common Asset Classes:
- Stocks: Higher potential returns, higher risk
- Bonds: Lower returns, lower risk, income generation
- Cash: Safety, liquidity, low returns
- Real Estate: Inflation hedge, income potential
- Commodities: Inflation protection, high volatility

Factors Influencing Allocation:
- Age and time horizon
- Risk tolerance
- Financial goals
- Income needs
- Tax considerations
- Market conditions

Strategic vs. Tactical Allocation:
Strategic allocation sets long-term targets based on your goals and risk tolerance. Tactical allocation involves short-term adjustments based on market conditions or opportunities.

Rebalancing:
Rebalancing involves selling investments that have increased in value and buying those that have decreased to maintain your target allocation. This helps manage risk and can improve returns over time.

Professional Guidance:
Consider consulting with a financial professional to develop an appropriate asset allocation strategy based on your individual circumstances and goals.""",
        "topic": "asset_allocation",
        "difficulty": "intermediate",
        "url": "https://www.sec.gov/investor/bulletins/asset-allocation"
    }
]

# Modern Portfolio Theory Sample Content
MPT_CONTENT = [
    {
        "title": "Modern Portfolio Theory: Introduction",
        "content": """Modern Portfolio Theory: Introduction

Modern Portfolio Theory (MPT), developed by Harry Markowitz in 1952, revolutionized investment management by introducing a mathematical framework for portfolio construction and optimization. Markowitz was awarded the Nobel Prize in Economics in 1990 for this groundbreaking work.

Core Concepts of Modern Portfolio Theory:

1. Expected Return: The weighted average of individual asset returns in a portfolio
2. Risk (Standard Deviation): Measures the volatility of portfolio returns
3. Correlation: How different assets move in relation to each other
4. Diversification: Combining assets to reduce portfolio risk

The Efficient Frontier:
The efficient frontier represents the set of optimal portfolios that offer the highest expected return for a given level of risk. Portfolios below the efficient frontier are suboptimal, while those above are unattainable.

Mathematical Foundation:
Expected Return: E(Rp) = Σ(wi × E(Ri))
Where wi is the weight of asset i and E(Ri) is the expected return of asset i.

Portfolio Risk: σp = √[Σ(wi² × σi²) + ΣΣ(wi × wj × σi × σj × ρij)]
Where σi is the standard deviation of asset i and ρij is the correlation between assets i and j.

Key Insights:
- Risk can be reduced through diversification
- The combination of assets matters more than individual asset selection
- Correlation is crucial for effective diversification
- There's an optimal trade-off between risk and return

Practical Applications:
- Portfolio optimization algorithms
- Risk management strategies
- Asset allocation decisions
- Performance measurement and attribution

Limitations:
- Assumes normal distribution of returns
- Relies on historical data for predictions
- Doesn't account for behavioral factors
- May not capture extreme market events

Despite these limitations, MPT remains a fundamental framework for modern investment management and portfolio construction.""",
        "topic": "modern_portfolio_theory",
        "difficulty": "advanced",
        "url": "https://www.investopedia.com/terms/m/modernportfoliotheory.asp"
    },
    {
        "title": "Capital Asset Pricing Model (CAPM)",
        "content": """Capital Asset Pricing Model (CAPM)

The Capital Asset Pricing Model (CAPM) is an extension of Modern Portfolio Theory that describes the relationship between systematic risk and expected return for assets, particularly stocks. Developed by William Sharpe, John Lintner, and Jan Mossin, CAPM provides a framework for determining the appropriate required rate of return for an investment.

CAPM Formula:
E(Ri) = Rf + βi × (E(Rm) - Rf)

Where:
- E(Ri) = Expected return on investment i
- Rf = Risk-free rate
- βi = Beta of investment i
- E(Rm) = Expected return of the market
- (E(Rm) - Rf) = Market risk premium

Key Components:

1. Risk-Free Rate (Rf):
   - Return on investment with no risk
   - Typically uses U.S. Treasury yields
   - Represents the time value of money

2. Beta (β):
   - Measures systematic risk relative to the market
   - β = 1: Same volatility as market
   - β > 1: More volatile than market
   - β < 1: Less volatile than market
   - β = 0: No correlation with market

3. Market Risk Premium:
   - Extra return investors demand for taking market risk
   - Historical average: 5-7% annually
   - Varies based on market conditions and investor sentiment

Security Market Line (SML):
The SML represents the CAPM relationship graphically, plotting expected return against beta. All properly priced securities should lie on this line.

Applications:
- Cost of equity calculation
- Portfolio performance evaluation
- Capital budgeting decisions
- Investment analysis and valuation

Assumptions:
1. Investors are rational and risk-averse
2. Markets are efficient
3. No transaction costs or taxes
4. Investors can borrow and lend at risk-free rate
5. All investors have same investment horizon

Critiques and Limitations:
- Unrealistic assumptions
- Single factor model (only market risk)
- Beta instability over time
- Doesn't account for other risk factors

Despite limitations, CAPM remains widely used in finance for its simplicity and intuitive appeal in understanding risk-return relationships.""",
        "topic": "capm",
        "difficulty": "advanced",
        "url": "https://www.investopedia.com/terms/c/capm.asp"
    },
    {
        "title": "Efficient Market Hypothesis",
        "content": """Efficient Market Hypothesis (EMH)

The Efficient Market Hypothesis, developed by Eugene Fama, states that asset prices fully reflect all available information. This theory has important implications for investment strategies and market behavior.

Three Forms of Market Efficiency:

1. Weak Form Efficiency:
   - Past price information is reflected in current prices
   - Technical analysis cannot consistently beat the market
   - Future price movements are independent of past movements

2. Semi-Strong Form Efficiency:
   - All publicly available information is reflected in prices
   - Fundamental analysis cannot consistently beat the market
   - News and announcements are quickly incorporated into prices

3. Strong Form Efficiency:
   - All information (public and private) is reflected in prices
   - Even insider information cannot provide excess returns
   - Markets are perfectly efficient

Implications for Investors:

1. Passive Investing:
   - Index funds and ETFs can outperform most active managers
   - Market returns are achievable with low-cost strategies
   - Stock picking is unlikely to generate consistent alpha

2. Market Timing:
   - Impossible to consistently time market movements
   - Buy and hold strategies tend to outperform timing strategies
   - Market timing adds costs without improving returns

3. Diversification:
   - Diversification is the primary way to manage risk
   - Market risk cannot be eliminated through diversification
   - Asset allocation becomes the key decision

Evidence Supporting EMH:
- Most mutual funds underperform their benchmarks
- Index funds consistently beat active managers
- Price adjustments occur rapidly to new information
- Limited evidence of predictable patterns in returns

Criticisms and Challenges:
- Behavioral finance suggests markets aren't always rational
- Market bubbles and crashes occur periodically
- Some investors consistently outperform markets
- Information asymmetry exists in markets

Practical Takeaways:
- Focus on low-cost, diversified investments
- Avoid market timing and frequent trading
- Accept that you can't consistently beat the market
- Emphasize asset allocation over security selection

The EMH suggests that the best investment strategy for most investors is to buy and hold a diversified portfolio of low-cost index funds.""",
        "topic": "efficient_markets",
        "difficulty": "advanced",
        "url": "https://www.investopedia.com/terms/e/efficientmarkethypothesis.asp"
    }
]

async def add_sec_content(agent: EducationAgent):
    """Add SEC Investor.gov content to the knowledge base"""
    print("🏛️ Adding SEC Investor.gov content...")
    
    for i, content_data in enumerate(SEC_CONTENT, 1):
        doc = Document(
            content=content_data["content"],
            source="SEC Investor.gov",
            url=content_data["url"],
            chunk_id=f"sec_{content_data['topic']}_{i:02d}",
            metadata={
                "title": content_data["title"],
                "topic": content_data["topic"],
                "difficulty": content_data["difficulty"],
                "word_count": len(content_data["content"].split()),
                "content_type": "regulatory_guidance"
            }
        )
        
        await agent.add_document(doc)
        print(f"  ✅ Added: {content_data['title']}")
    
    print(f"📊 Added {len(SEC_CONTENT)} SEC documents")

async def add_mpt_content(agent: EducationAgent):
    """Add Modern Portfolio Theory content to the knowledge base"""
    print("📈 Adding Modern Portfolio Theory content...")
    
    for i, content_data in enumerate(MPT_CONTENT, 1):
        doc = Document(
            content=content_data["content"],
            source="Investopedia",
            url=content_data["url"],
            chunk_id=f"mpt_{content_data['topic']}_{i:02d}",
            metadata={
                "title": content_data["title"],
                "topic": content_data["topic"],
                "difficulty": content_data["difficulty"],
                "word_count": len(content_data["content"].split()),
                "content_type": "portfolio_theory"
            }
        )
        
        await agent.add_document(doc)
        print(f"  ✅ Added: {content_data['title']}")
    
    print(f"📊 Added {len(MPT_CONTENT)} MPT documents")

async def main():
    """Main function to add additional RAG content"""
    print("🚀 Adding Additional RAG Content to Finance Education Agent")
    print("=" * 60)
    
    # Initialize the agent
    agent = EducationAgent()
    await agent.initialize()
    
    print(f"📚 Current document count: {agent.collection.count()}")
    
    # Add SEC content
    await add_sec_content(agent)
    
    # Add MPT content
    await add_mpt_content(agent)
    
    # Final count
    final_count = agent.collection.count()
    print(f"\n📊 Final document count: {final_count}")
    print(f"📈 Added {final_count - agent.collection.count() + len(SEC_CONTENT) + len(MPT_CONTENT)} new documents")
    
    print("\n✅ Additional RAG content successfully added!")
    print("\n🎯 New Topics Available:")
    print("  • SEC regulatory guidance (mutual funds, ETFs, asset allocation)")
    print("  • Modern Portfolio Theory (efficient frontier, CAPM, efficient markets)")

if __name__ == "__main__":
    asyncio.run(main())
