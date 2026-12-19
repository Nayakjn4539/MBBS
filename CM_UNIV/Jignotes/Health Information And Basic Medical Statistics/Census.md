---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 566
---

# Census

### **Definition of Census**
The United Nations defines a census as _"the total process of collecting, compiling and publishing demographic, economic and social data pertaining at a specified time or times, to all persons in a country or delimited territory"_. It serves as a massive undertaking to contact every member of the population in a given timeframe to establish a baseline for national data.

### **Historical Background and Legal Framework in India**
*   **First Census:** The first regular census in India was conducted in **1881**. 
*   **Interval:** It is conducted at regular intervals of **10 years**.
*   **Timing:** Usually conducted at the end of the first quarter of the first year in each decade (e.g., March 1st or March 31st), because most people are usually resident in their own homes during that period.
*   **Legislation:** Governed by the **Indian Census Act of 1948**.
*   **Supreme Authority:** The **Registrar General and Census Commissioner of India**, operating under the **Ministry of Home Affairs**.

### **Systems of Census Collection**
There are two primary methods of counting individuals during a census:
| **System** | **Description** | **Usage in India** |
| :--- | :--- | :--- |
| **De facto (Date System)** | Counting individuals based on where they are physically found on a specific reference night. | Followed in India up until **1931**. Discarded as it was not operationally feasible to count everyone in a single night. |
| **De jure System** | Counting individuals at their usual place of permanent residence, regardless of where they are on census day. | Followed in India since **1941** till date. |

### **Types of Information Collected**
A census goes far beyond a simple head count. It is a mine of information containing:
1.  **Demographic data:** Total count, age, sex distribution, marital status.
2.  **Social characteristics:** Language spoken, literacy, educational level, citizenship, place of birth, rural vs. urban distribution.
3.  **Economic characteristics:** Occupation, economic status, working vs. non-working population.
4.  **Fertility data:** Number of children born alive to women between two censuses.

### **Uses of Census in Public Health**

*💡 Mnemonic to remember the uses of Census: **DRACULA***
*   **D** – **Denominator** provision: Census provides the essential denominator (mid-year population) needed to calculate vital rates like birth rates, death rates, and disease prevalence/incidence.
*   **R** – **Resource** allocation: Helps in planning health facilities (PHCs, CHCs, hospital beds) based on population density and distribution.
*   **A** – **Assessment** of growth: Used to compute the average annual and decadal rate of population growth between two censuses.
*   **C** – **Community** diagnosis: Helps define the age-sex structure (Population Pyramid) to understand the demographic burden.
*   **U** – **Understanding** trends: Serves as a baseline to track changes in literacy, urbanization, and sex ratio.
*   **L** – **Local** and national planning: Aids in framing national health policies and targeted welfare programs (e.g., MCH services, school health).
*   **A** – **Action** and Research: Serves as a frame of reference for biomedical, human ecology, and social science research.

### **Drawbacks and Limitations**
Despite its massive utility, the census has several practical limitations:
*   **Time-consuming:** The massive scale means full results take several years to process, compile, and publish; thus, real-time data is rarely available quickly.
*   **Resource intensive:** Requires enormous organization, vast preparation, and huge financial and trained manpower deployment.
*   **Data Errors:** 
    *   Misinterpretation of terms by untrained enumerators.
    *   Dishonest manipulation of figures by field workers.
    *   Recall bias and ignorance of respondents (e.g., _age is often recorded in multiples of 5_ due to digit preference).
    *   Lack of proper rapport between investigator and community leading to incorrect information.

### **Highlights of the 2011 Census of India**
*   **Slogan:** _"Our Census, Our Future"_.
*   **Significance:** 15th Census since 1872, and the 7th after independence.
*   **Methodology:** Conducted in two phases: House listing/Housing census (April-Sept 2010) and Population enumeration (Feb-March 2011).
*   **Census Stop (Reference Time):** 00:00 hours on 1st March 2011.
*   **New Additions (First time activities):** Introduction of **Biometrics** (10 fingerprints, iris scan), creation of the National Population Register (NPR), and allocation of Unique Identity Numbers (UID/Aadhaar).
*   **Key Findings:**
    *   *Total Population:* 1.21 billion (1210 million).
    *   *Sex Ratio:* 940 females per 1000 males.
    *   *Child Sex Ratio (0-6 years):* 914 girls per 1000 boys.
    *   *Literacy Rate:* 74.04% (Males: 82.14%, Females: 65.46%).
    *   *Decadal Growth Rate:* 17.64%.

> [!warning] Diagram Alert
> Flowchart depicting the chronological phases of a Census operation, from preparatory mapping and house-listing, down to population enumeration, data compilation, and final publication by the Registrar General of India

### **Public Health & Clinical Relevance**
In community medicine, standard health surveillance relies strictly on population-based rates, not absolute numbers. A hospital cannot determine the incidence of tuberculosis in a district merely by counting patients; it absolutely requires the precise population denominator provided by the census to calculate the _Incidence Rate_ per 100,000 population. Without census data, calculating indicators like Infant Mortality Rate (IMR), Maternal Mortality Ratio (MMR), or executing sampling strategies (like Cluster Random Sampling for immunization coverage) would be statistically impossible.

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
