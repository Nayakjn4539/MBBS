---
status: Exam2
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 235
---

# What is the Poshan Abhiyan initiative and how

### **POSHAN Abhiyaan (National Nutrition Mission)**

**POSHAN Abhiyaan** (Prime Minister’s Overarching Scheme for Holistic Nourishment), also known as the **National Nutrition Mission (NNM)**, is the Government of India's flagship programme launched to draw national attention and take action against malnutrition in a mission-mode. Launched in 2017-2018, it serves as the apex body to monitor, supervise, fix targets, and guide nutrition-related interventions across various Ministries. 

#### **Vision and Core Approach**
*   **Vision:** To ensure the attainment of a malnutrition-free India by 2022. It specifically strives to reduce the prevalence of stunting from 38.4% (NFHS-4) to 25% by 2022, a target popularly known as *"Mission 25 by 2022"*.
*   **Approach:** It operates on a robust **Life Cycle Approach**, focusing on the crucial windows of opportunity to prevent malnutrition.
*   **Target Beneficiaries:** Children (0-6 years), adolescent girls, pregnant women, and lactating mothers.

> [!warning] Diagram Alert
> A flowchart depicting the interconnected pillars of POSHAN Abhiyaan, showcasing the Life Cycle Approach linking pregnant women, lactating mothers, infants, children, and adolescent girls

---

### **Time-Bound Targets of POSHAN Abhiyaan**

The mission sets specific, quantifiable targets to be achieved annually. 

| **Nutritional Indicator** | **Target Population** | **Annual Reduction Target** | **Total Target (over 3 years)** |
| :--- | :--- | :--- | :--- |
| **Stunting** | Children (0-6 years) | **2%** per annum | 6 percentage points |
| **Underweight** | Children (0-6 years) | **2%** per annum | 6 percentage points |
| **Low Birth Weight (LBW)** | Newborns | **2%** per annum | 6 percentage points |
| **Anemia** | Children (6-59 months) | **3%** per annum | 9 percentage points |
| **Anemia** | Women & Adolescent Girls (15-49 yrs) | **3%** per annum | 9 percentage points |

> **💡 Funny Mnemonic to Remember the Targets:**
> **"SUAL: So Uncle Ate Laddoos!"** 
> *   **S**tunting (⬇ 2%)
> *   **U**nderweight (⬇ 2%)
> *   **A**nemia (⬇ 3%)
> *   **L**ow Birth Weight (⬇ 2%)
> *(Remember: Anemia is the greedy one, so it gets 3%, the rest get 2%)*

---

### **Key Pillars and Strategies (How it Addresses the Challenge)**

To effectively combat the multifaceted nature of malnutrition, POSHAN Abhiyaan relies on several structural pillars:

**1. Inter-sectoral Convergence**
Malnutrition cannot be solved by health departments alone. POSHAN ensures cross-sectoral convergence by mapping and linking various schemes such as Anganwadi Services (ICDS), Pradhan Mantri Matru Vandana Yojana (PMMVY), Janani Suraksha Yojana (JSY), National Health Mission (NHM), and the Swachh Bharat Mission (Sanitation).

**2. Focus on the "First 1000 Days"**
It implements a high-impact package of interventions strictly focusing on the first 1,000 days of a child's life (from conception up to 2 years of age), which is the most critical period for physical and cognitive development.

**3. Technology and ICT-Based Real-Time Monitoring**
*   **POSHAN Tracker (ICDS-CAS):** It remodels nutrition monitoring by leveraging technology through the Integrated Child Development Services-Common Application Software (now called the POSHAN Tracker Tool).
*   It systematically eliminates the use of cumbersome manual physical registers by Anganwadi Workers (AWWs).

**4. Jan Andolan (Community Mobilization)**
It transforms nutrition into a mass movement (*Jan Andolan*) by ramping up behavior change communication, ensuring communities take active ownership of their nutritional practices.

**5. Capacity Building & Incentivization**
*   **Incremental Learning Approach (ILA):** Used to continuously improve the capacities and skills of frontline workers (like ASHA and AWWs).
*   States, Union Territories, and Anganwadi Workers are financially incentivized for meeting targets and actively using IT-based tools. 

**6. Measurement of Height at AWCs**
Historically, Anganwadi centers primarily measured weight. POSHAN Abhiyaan introduced the mandatory measurement of height for children at AWCs to accurately detect and track *stunting*.

> **💡 Mnemonic to Remember the Pillars of POSHAN:**
> **"I CARE"** about Nutrition!
> *   **I** - **I**CT & Real-time Monitoring (POSHAN Tracker)
> *   **C** - **C**onvergence of multiple schemes
> *   **A** - **A**dvocacy & *Jan Andolan* (Mass movement)
> *   **R** - **R**ewards & Incentives for health workers
> *   **E** - **E**ducation & Incremental Learning Approach

---

### **🩺 Clinical Relevance & Public Health Integration**
*   **Anemia Mukt Bharat (AMB):** The ambitious target of reducing anemia by 3% per year under POSHAN Abhiyaan led to the launch of the *Anemia Mukt Bharat* strategy. It utilizes a highly structured **6x6x6 strategy** (6 target beneficiary groups, 6 interventions, and 6 institutional mechanisms) to provide prophylactic Iron and Folic Acid (IFA) and deworming.
*   **Screening for Chronic Malnutrition:** By formally introducing infantometers and stadiometers at the village level, Medical Officers and health workers can now actively differentiate between *acute malnutrition* (wasting) and *chronic malnutrition* (stunting) and initiate early nutritional rehabilitation.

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
