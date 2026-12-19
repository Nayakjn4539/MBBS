---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Demography And Family Planning
up: 103.1
Date: 2026-07-31
Time: 09:52
video link:
---
# **Unmet Demand for Family Planning**

**Definition:** 
The *unmet need for family planning* refers to the condition where women who are sexually active and would prefer to avoid or delay becoming pregnant are nevertheless not using any method of contraception. It highlights the gap between women's reproductive intentions and their actual contraceptive behavior. 

*   **Current Burden:** According to NFHS-4, the unmet need for contraception is roughly 12-13%. NFHS-5 data reveals that the unmet need is highest (28%) among young women aged 15-24 years, predominantly for *spacing* births. 

> [!warning] Diagram Alert
> Flowchart illustrating the progression of unmet need for family planning, showcasing barriers on one side and government interventions bridging the gap on the other

---

### **Contributing Factors to Unmet Demand**

The factors contributing to the unmet demand for family planning are multifactorial, spanning from individual misconceptions to systemic health delivery gaps.

**Mnemonic to remember the factors:** **<u>M.I.S.S.E.D.</u>**
*   **M**isconceptions and Myths
*   **I**naccessibility of Services
*   **S**on Preference
*   **S**ide-effect Fears
*   **E**mpowerment Lack
*   **D**isapproval by Family

**1. Socio-Cultural and Knowledge Factors:**
*   **Opposition from Family:** Disapproval or opposition from the husband, mother-in-law, or other relatives.
*   **Son Preference:** Deep-rooted cultural beliefs and a strong preference for a male child often delay the adoption of permanent or spacing methods.
*   **Misconceptions:** Irrational beliefs, such as the myth that contraceptives cause permanent infertility or that vasectomy causes impotency and loss of libido.
*   **Low Women’s Empowerment:** Low female literacy rates, lower social status of women, and lack of financial independence reduce a woman's ability to make reproductive decisions.

**2. Service and System-Related Factors:**
*   **Fear of Side Effects:** Apprehensions regarding the medical side effects of contraceptives (e.g., bleeding with IUDs, weight gain with OCPs).
*   **Inconvenient Services:** Poor quality of care, lack of privacy, and unsatisfactory services at local health centers.
*   **Lack of Availability:** Shortage of trained medical personnel and frequent stock-outs of contraceptive supplies in rural or remote areas.

---

### **How the Unmet Demand is Being Addressed**

The Government of India has shifted from a top-down, target-oriented approach to a demand-driven approach to tackle these barriers effectively. The **immediate objective of the National Population Policy (NPP) 2000** is specifically to address the unmet needs for contraception, healthcare infrastructure, and health personnel.

#### **1. Mission Parivar Vikas (MPV)**
Launched specifically for 146 high Total Fertility Rate (TFR > 3) districts to dramatically increase access to contraceptives and family planning services. 
*   **Nayi Pehl Kits:** A family planning kit given to newly married couples by ASHA workers to promote spacing.
*   **Saas Bahu Sammellan:** Community meetings to bridge the communication gap between mothers-in-law and daughters-in-law regarding reproductive choices.
*   **Saarthi:** Special IEC (Information, Education, and Communication) vehicles used for mass awareness.

#### **2. Expanding the "Cafeteria Approach"**
Couples are provided with a wide "basket of choices" to select a contraceptive method that best suits their social, cultural, and health needs.
*   **Newer Contraceptives added to the National Program:**
    *   **Antara:** Injectable Depot Medroxyprogesterone Acetate (DMPA) given every 3 months.
    *   **Chhaya (Centchroman):** A non-hormonal, once-a-week pill devoid of steroidal side effects.

#### **3. Grassroots Delivery & Financial Incentives**
*   **Home Delivery of Contraceptives (HDC):** ASHA workers deliver contraceptives (condoms, OCPs, and Emergency Contraceptive Pills) directly to the beneficiaries' doorsteps for a minimal fee, bypassing privacy and accessibility barriers.
*   **Ensuring Spacing at Birth (ESB):** Cash incentives are given to ASHAs to counsel couples to delay the first child by 2 years and ensure a 3-year spacing after the first child.
*   **Compensation Schemes:** Compensation for wage loss is provided for acceptors of sterilization (vasectomy and tubectomy), along with the *National Family Planning Indemnity Scheme (NFPIS)*, which provides insurance coverage in case of sterilization failure, complications, or death.

#### **4. Systemic Upgrades & Counseling**
*   **Fixed Day Static (FDS) Services:** Assured sterilization services are provided at health facilities on fixed days (e.g., twice a week at District Hospitals, fortnightly at CHCs) to ensure service availability.
*   **Community Needs Assessment Approach (CNAA):** The program has moved away from centrally enforced targets. Health workers now assess the specific needs of the community and calculate local contraceptive requirements, thereby improving the quality of care.
*   **GATHER Approach for Counseling:** Healthcare workers use this structured approach (*Greet, Ask, Tell, Help, Explain, Return*) to provide informed consent, dispel myths, and reduce drop-out rates.

---

### **Clinical Relevance in Practice**
> **Post-Partum Family Planning (PPFP):** The post-partum period is a critical window where women are a "captive audience" and highly receptive to family planning advice. Introducing **Post-Partum IUCD (PPIUCD)** within 48 hours of delivery intercepts the unmet need for spacing before the woman returns to her community, drastically reducing the chances of short-interval unintended pregnancies.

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