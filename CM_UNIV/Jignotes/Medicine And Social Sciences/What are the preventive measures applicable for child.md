---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 420
---

# What are the preventive measures applicable for child

### **Preventive Measures for Child Labour**

Child labour is a deeply rooted social issue primarily driven by poverty, unemployment, and lack of education. Preventing and controlling child labour requires a multi-pronged strategy encompassing constitutional, legislative, and developmental frameworks. 

#### **1. Constitutional Measures**
The Constitution of India provides dedicated safeguards to protect the tender age of children and ensure their development. 
*   **Article 24:** Strictly prohibits the employment of children below the age of _14 years_ in any factory, mine, or hazardous employment.
*   **Article 39:** Directs the state policies to prevent the abuse of children of tender age and ensures they are not forced by economic necessity to enter vocations unsuited to their age or strength.
*   **Article 45:** Mandates the provision of free and compulsory primary education for all children until they complete 14 years of age.

#### **2. Legislative Measures**
Robust laws are enforced to prohibit exploitation and regulate the working conditions of children.
*   **The Child Labour (Prohibition and Regulation) Act, 1986:** Prohibits children from working in hazardous occupations. Examples of banned industries include passenger/goods mail transport, carpet weaving, cement manufacturing, match/explosive/fireworks manufacturing, beedi making, mica cutting, abattoirs, and soldering processes. 
*   **Child Labour (Prohibition and Regulation) Amendment Rules, 2017:** Further fortifies the protection given to children against hazardous and exploitative labor.
*   **Consolidated Legal Codes:** It is recommended that all statutory provisions relating to children across various acts be grouped into _one comprehensive code_ to avoid loopholes and ensure strict enforcement.

#### **3. Developmental and Socio-Economic Measures**
Since child labour is a symptom of underlying socio-economic constraints, eradicating the root causes is vital.
*   **National Child Labour Project (NCLP) Scheme, 1988:** A developmental scheme designed specifically to rehabilitate working children.
*   **Poverty Alleviation:** Implementing national schemes to boost adult employment and family income so that families are not economically forced to send their children to work. 
*   **Educational Development:** Ensuring 100% enrollment and retention in primary schools through incentives like the _Mid-Day Meal Scheme_ to attract and retain children in the educational system. 

#### **4. Occupational Protection (Harm Reduction)**
In scenarios where child labour cannot be immediately and entirely abolished (such as non-hazardous family-based work), the strategy shifts to harm reduction.
*   **Regulation of Working Conditions:** Strict regulation of work hours, ensuring sufficient rest intervals, and a ban on night duties for young adolescents.
*   **Health Hazards Protection:** Shielding working youths from occupational abuse, physical exploitation, and exposure to toxic substances.

---

### **Summary of Child Labour Prevention**

| Category | Key Interventions | Core Objective |
| :--- | :--- | :--- |
| **Constitutional** | Articles 24, 39, and 45 | Ban hazardous work (<14 yrs), prevent abuse, ensure free primary education. |
| **Legislative** | Child Labour Act (1986), Amended Rules (2017) | Criminalize the employment of children in hazardous sectors (e.g., beedi making, mining). |
| **Developmental** | NCLP Scheme (1988), Poverty alleviation | Rehabilitate working children, improve family socio-economic status. |
| **Protective** | Regulating working conditions | Protect children in permitted work from health hazards and exploitation. |

---

### **Mnemonic to Remember Preventive Measures**
To easily recall the core interventions against child labor, remember that **KIDS** need **C.A.R.E.**:

*   **C** - **C**onstitutional Rights (Articles 24, 39, 45)
*   **A** - **A**cts & Legislation (Child Labour Prohibition Act, 1986)
*   **R** - **R**ehabilitation & Developmental Schemes (NCLP 1988)
*   **E** - **E**ducation for all (Free & compulsory primary education)

---

### **Clinical Relevance**
Child labourers are highly vulnerable to _occupational hazards_ due to their developing bodies. They consistently show lower physical and mental growth parameters compared to their non-working peers. Common clinical presentations include severe malnutrition, stunting, chronic respiratory diseases (like pneumoconiosis from dust in carpet weaving or mining), musculoskeletal deformities from carrying heavy loads, and psychosocial trauma due to physical and emotional abuse. Proper medical rehabilitation and pediatric surveillance are critical when these children are rescued. 

> [!warning] Diagram Alert
> A multi-sectoral flowchart illustrating the pillars of child labour prevention: Constitutional Safeguards leading to Legislative Acts, branching into Developmental Rehabilitation Schemes, and ultimately resulting in Health & Occupational Protection.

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
