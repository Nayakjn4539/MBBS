---
status: Exam2
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 249
---

### **Objectives and Targets of the National Family Welfare Program**

The National Family Welfare Program in India aims to improve the overall quality of life by stabilizing the population and ensuring the health of mothers and children. Initially starting with a purely clinic-based approach, it has evolved into a comprehensive, voluntary, and community-oriented family welfare model. 

#### **Core Objectives**
1. **Reduce the Birth Rate:** The fundamental objective is to limit the number of children per couple, ultimately driving down the national birth rate to manageable levels.
2. **Promote the "Small Family Norm":** Symbolized by the famous _inverted red triangle_, the program advocates the 2-child norm. Key promotional themes include: _"Sons or Daughters - two will do"_, _"Second child after 3 years"_, and _"Universal immunization"_.
3. **Enhance Quality of Life:** By promoting responsible parenthood, the program ensures that parents' physical, social, and economic resources are adequate for the health and welfare of all family members.

> [!warning] Diagram Alert
> Flowchart depicting the cascade of National Family Welfare Program objectives: Immediate (Addressing unmet contraceptive needs & Infrastructure) ➔ Medium-term (TFR = 2.1) ➔ Long-term (Stable Population by 2045)

---

#### **Goals Under the National Population Policy (NPP) 2000**
The objectives of the Family Welfare Program are strongly anchored in the National Population Policy (NPP) 2000, which defined target-free, voluntary, and informed choices for citizens.

| **Objective Type** | **Timeline** | **Specific Target** |
| :--- | :--- | :--- |
| **Immediate** | Short-term | Address the unmet needs for contraception, health infrastructure, and health personnel; provide integrated basic reproductive and child health (RCH) care. |
| **Medium-term** | By 2010 | Bring the Total Fertility Rate (TFR) down to replacement levels (**TFR = 2.1**). |
| **Long-term** | By 2045 | Achieve a **stable population** at a level consistent with sustainable economic growth, social development, and environmental protection. |

---

#### **Key Socio-Demographic Targets** 
To achieve population stabilization, specific socio-demographic targets were set (initially targeted for 2010):

*   **Mortality Reduction:** 
    *   Reduce Infant Mortality Rate (IMR) to **< 30 per 1,000 live births**.
    *   Reduce Maternal Mortality Ratio (MMR) to **< 100 per 100,000 live births**.
*   **Maternal & Child Health Care:**
    *   Achieve **80% institutional deliveries** and **100% deliveries by trained persons**.
    *   Achieve **universal (100%) immunization** of children against all vaccine-preventable diseases.
*   **Marriage & Education:**
    *   Promote delayed marriage for girls—strictly **not before 18 years**, and preferably after 20 years of age.
    *   Make school education up to age 14 free and compulsory, reducing dropouts at primary and secondary levels to below 20%.
*   **Access & Registration:**
    *   Achieve **100% registration** of births, deaths, marriages, and pregnancies.
    *   Provide universal access to counseling, information, and fertility regulation services with a wide "cafeteria choice" of contraceptives.
*   **Disease Control:**
    *   Contain the spread of HIV/AIDS and integrate the management of Reproductive Tract Infections (RTI) and Sexually Transmitted Infections (STI).
    *   Prevent and control communicable diseases.

---

#### **Steps to Implement and Achieve the Targets**
To successfully realize these demographic and welfare targets, the program relies on the following steps:
1.  **Direct Motivation:** Motivating every _eligible couple_ (where the wife is in the reproductive age of 15-45 years) to adopt the 2-child norm voluntarily.
2.  **Doorstep Delivery:** Making knowledge and a wide variety of contraceptive methods freely and easily accessible at the community's doorstep through effective administrative machinery and grassroots workers (like ASHA and ANM).
3.  **Social Reforms:** Executing proactive social measures, including enforcing the minimum age of marriage, providing safe abortion facilities (under the MTP Act), delivering sex education in schools/colleges, and removing deep-rooted moral and religious taboos regarding contraception. 

---

**🌟 Mnemonic to remember the Socio-Demographic Targets:** 
Just remember **"M I C R O S I P"** (Like taking a _Micro Sip_ of health!):
*   **M**arriage delayed (>18, preferably >20 years)
*   **I**mmunization (100% Universal)
*   **C**ontraception (Address unmet needs)
*   **R**egistration (100% of births, deaths, pregnancies)
*   **O**bjective TFR (Achieve 2.1 Replacement level)
*   **S**table population (by 2045)
*   **I**nstitutional deliveries (80%, with 100% trained personnel)
*   **P**revent Mortality (IMR < 30, MMR < 100)

---

**🩺 Clinical & Public Health Relevance:**
Family planning is not just about population control; it is a life-saving medical intervention. Limiting the number of births and proper spacing directly prevents maternal mortality by reducing the risks of uterine rupture, postpartum hemorrhage, and severe anemia. Furthermore, birth intervals of 2 to 3 years dramatically decrease infant mortality and safeguard the child from infectious gastroenteritis and malnutrition, ensuring better growth and intellectual development.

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
