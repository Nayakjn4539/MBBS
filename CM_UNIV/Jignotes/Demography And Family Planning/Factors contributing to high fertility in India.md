---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 260
---

### **Factors Contributing to High Fertility in India**

Fertility in India is influenced by a complex interplay of biological, socio-economic, and cultural determinants. The persistently high birth rate is a multifactorial issue that forms a vicious cycle with poverty and high infant mortality. 

> [!warning] Diagram Alert
> A web of causation flowchart showing the interplay of Biological, Socio-economic, and Cultural factors converging into "High Fertility in India"

To easily remember the factors responsible for high fertility, use the mnemonic **"CHILDREN"**:

*   **C** - **C**ustoms and Traditional Beliefs
*   **H** - **H**abit of Family Planning is Absent
*   **I** - **I**lliteracy (especially female)
*   **L** - **L**ow Standard of Living
*   **D** - **D**emographic Factors (Universality of marriage & Early puberty)
*   **R** - **R**eligion and Caste
*   **E** - **E**arly Marriages
*   **N** - **N**utritional Factors

---

#### **1. Demographic and Biological Factors**
*   **Universality of Marriage:** In India, marriage is considered universal and sacramental. Almost everyone gets married sooner or later, meaning the entire adult population is exposed to the risk of reproduction.
*   **Early Marriages:** Despite the legal age of marriage being 18 for girls and 21 for boys, early marriages are still prevalent. Historically, about 60% of girls aged 15–19 were already married, which drastically widens their reproductive window.
*   **Early Puberty:** Indian girls tend to attain puberty early, typically between 12 and 14 years of age, prolonging their biological reproductive life span. 

#### **2. Socio-Economic Factors**
*   **Low Level of Literacy:** There is a direct inverse association between education and fertility. Female illiteracy is the greatest barrier to fertility reduction; women with no schooling have significantly higher total fertility rates (TFR) compared to educated women. 
*   **Low Standard of Living:** Poverty and high fertility go hand-in-hand. In low socio-economic strata, children are viewed as a "poor man's wealth" and an economic asset, providing free labor and old-age security for parents.

#### **3. Cultural and Religious Factors**
*   **Traditional Customs and Habits:** Deep-rooted cultural norms dictate that every woman must marry and every man must have a son. The strong *preference for a male child* often drives couples to continue reproducing until they have one or more sons. Children are widely considered a "gift of God" whose births should not be obstructed.
*   **Religion and Caste:** Fertility rates vary across different communities. For instance, Muslims historically demonstrate a higher fertility rate than Hindus, and within the Hindu community, lower socio-economic castes tend to have a higher fertility rate than higher castes.

#### **4. Programmatic and Other Factors**
*   **Absence of Family Planning Habit:** Family planning is a relatively recent concept and has not historically been a part of the marital mores of the people. There remains a significant *unmet need* for contraception, especially spacing methods among younger couples.
*   **Nutrition:** Paradoxically, poorly-fed societies generally exhibit higher fertility rates, while well-fed societies have lower fertility. The effect of nutrition on fertility is largely indirect, tied to socio-economic status. 

---

### **Public Health Relevance**
*   **The Vicious Cycle:** High fertility is directly linked to high **Infant Mortality Rate (IMR)** and high **Maternal Mortality Ratio (MMR)**. Repeated, closely spaced pregnancies exhaust maternal iron stores, leading to severe anemia, low birth weight (LBW) babies, and increased risk of obstetric complications.
*   **Development as a Contraceptive:** The World Population Conference in Bucharest famously stated that *"Development is the best contraceptive"*. Fertility rates naturally decline when female literacy improves, the age of marriage is raised, and the standard of living increases.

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
