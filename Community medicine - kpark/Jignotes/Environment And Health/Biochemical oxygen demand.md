---
status: pending
tags: []
subject: Community Medicine
topic: ENVIRONMENT & HEALTH
up: 152.3
---

# Biochemical oxygen demand

### Biochemical Oxygen Demand (BOD)

**Definition**
[[Biochemical oxygen demand#Biochemical oxygen demand|Biochemical Oxygen Demand]] (BOD) is defined as the amount of **dissolved oxygen** needed by aerobic biological organisms to break down organic material present in a given water sample at a certain temperature over a specific time period.

It is the most important test done to assess the "strength" of sewage or the extent of organic pollution in water.

**The Standard BOD Test**
The standard test measures the amount of oxygen absorbed by a sample of sewage under specific conditions:
*   **Time Period:** 5 days
*   **Temperature:** 20°C
*   **Mechanism:** Aerobic destruction of organic matter by living organisms.

**Interpretation of Values**
The BOD value indicates the organic load of the water.
*   **Natural Waters:** BOD is approximately **1 mg/litre**.
*   **Untreated Domestic Sewage:** Ranges typically around **300 mg/litre**.

**Classification of Sewage Strength**
Based on BOD levels, sewage is classified as follows:

| Strength of Sewage | BOD Level |
| :--- | :--- |
| **Weak Sewage** | < 100 mg/L |
| **Medium Sewage** | 100 - 300 mg/L |
| **Strong Sewage** | > 300 mg/L |

**Public Health & Environmental Importance**
1.  **Indicator of Pollution:** High BOD indicates high organic pollution.
2.  **Impact on Aquatic Life:** If sewage with high BOD is discharged into a river, the bacteria will consume the river's dissolved oxygen to break down the waste. This depletion of oxygen leads to the death of fish and other aquatic life.
3.  **Nuisance:** High BOD and low oxygen favor anaerobic decomposition, leading to the production of foul-smelling gases like hydrogen sulphide (H2S).
4.  **Treatment Plant Design:** It helps in determining the load on sewage treatment plants and designing appropriate purification methods (like oxidation ponds or trickling filters).

**Difference from Chemical Oxygen Demand (COD)**
While BOD measures oxygen required by *biological* organisms, **COD (Chemical Oxygen Demand)** measures the oxygen equivalent of the organic matter susceptible to oxidation by a strong *chemical* oxidizer (like potassium dichromate).
*   COD is faster to determine than BOD.
*   COD values are generally higher than BOD values for the same sample.

> [!warning] Diagram Alert
> A graph showing the curve of oxygen consumption over 5 days at 20 degrees Celsius, depicting the 'BOD curve'
```mermaid
graph TD
    classDef carbon fill:#e1f5fe,stroke:#03a9f4,stroke-width:2px;
    classDef nitrogen fill:#efebe9,stroke:#795548,stroke-width:2px;
    
    subgraph Carbonaceous_Stage ["First-Stage BOD: Carbonaceous Demand (Days 1-5)"]
        D0["Day 0: 0% Consumption"] --> D1["Day 1: ~21% Consumption"]
        D1 --> D2["Day 2: ~37% Consumption"]
        D2 --> D3["Day 3: ~50% Consumption"]
        D3 --> D4["Day 4: ~60% Consumption"]
        D4 --> D5["Day 5: Standard BOD5 ~68% Consumption"]
    end
    
    subgraph Nitrogenous_Stage ["Second-Stage BOD: Nitrogenous Demand Starts after Day 5-10"]
        D5 --> D10["Day 10: ~90% Carbonaceous Ultimate Demand"]
        D10 --> N11["Day 10+: Nitrification begins"]
        N11 --> N15["Day 15+: Oxidation of Ammonia to Nitrites & Nitrates"]
    end

    style D0 fill:#fff,stroke:#333,stroke-width:2px;
    class D1,D2,D3,D4,D5,D10 carbon;
    class N11,N15 nitrogen;
```
**Mnemonic**
To remember the standard test conditions:
**"BOD plays a T-20 match for 5 Days"**
*   **T-20:** Temperature **20°C**
*   **5 Days:** Duration of the test

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
