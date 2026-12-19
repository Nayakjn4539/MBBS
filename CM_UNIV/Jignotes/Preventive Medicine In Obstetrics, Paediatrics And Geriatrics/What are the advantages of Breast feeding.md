---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 338
---

# What are the advantages of Breast feeding

### **Advantages of Breastfeeding**

Breast milk is the most suitable, economic, nutritious, and specific food for infants. It provides a comprehensive range of benefits that can be categorized into advantages for the baby, the mother, the family, and the society.

#### **1. Advantages to the Baby**
*   **Nutritional Superiority:** Breast milk contains all the necessary nutrients in balanced proportions required for the optimal growth and development during the first 6 months of life.
    *   **Proteins:** It has a lower protein content (1.1 g/dl) compared to cow's milk, which safely lowers the solute load on the infant's immature kidneys. It is rich in *taurine* and *cysteine*, which are essential for neurotransmission and neuromodulation.
    *   **Carbohydrates:** High lactose content enhances calcium absorption and promotes the growth of beneficial *Lactobacilli* in the intestine, inhibiting harmful bacteria.
    *   **Fats:** Rich in polyunsaturated fatty acids (PUFAs), specifically linoleic and oleic acids, which are crucial for the myelination of the nervous system. 
    *   **Vitamins & Minerals:** It has highly bioavailable iron (uptake is up to 70%, compared to 30% in cow's milk) which prevents anemia. It also contains vitamins A, C, D, and E.
*   **Immunological Protection:** Colostrum and mature breast milk are rich in secretory **IgA**, macrophages, lymphocytes, lactoferrin, interferons, and lysozyme. This provides potent protection against diarrheal diseases, acute respiratory infections (ARI), and necrotizing enterocolitis.
*   **Cognitive & Visual Development:** Special fatty acids in breast milk lead to better visual acuity and an increased Intelligence Quotient (IQ), often scoring about 8 points higher than non-breastfed babies.
*   **Prevention of Chronic Diseases:** It protects babies from childhood obesity and reduces the future risk of developing hypertension, coronary heart disease (CHD), and diabetes mellitus in adulthood.
*   **Allergy Prevention:** There is zero risk of milk allergy in exclusively breastfed infants, and it provides physiological adaptation that protects against the development of bronchial asthma.
*   **Physical Development:** The act of suckling aids in the proper structural development of the infant's jaws and teeth.
*   **Biochemical Benefits:** Prevents neonatal complications like hypocalcemia and hypomagnesemia.

#### **2. Advantages to the Mother**
*   **Obstetric Recovery:** Sucking stimulates oxytocin release, which reduces postpartum hemorrhage (PPH) and promotes rapid uterine involution.
*   **Natural Contraception:** Lactation suppresses ovulation, leading to lactational amenorrhea. This provides a natural method of family planning and helps in proper birth spacing.
*   **Cancer Protection:** Prolonged breastfeeding significantly lowers the mother's risk of developing ovarian and breast cancers.
*   **Metabolic & Bone Health:** It helps in early restoration of body weight/shape, acts as an anti-diabetogenic factor (reduces insulin requirements for diabetic mothers), and protects against osteoporosis.

#### **3. Advantages to the Mother-Child Unit**
*   **Emotional Bonding:** Promotes close physical and emotional bonds between the mother and the baby, leading to better parent-child adjustment and psychological security.

#### **4. Advantages to the Family and Society**
*   **Economical and Convenient:** It is safe, clean, hygienic, cheap, and always available to the infant at the correct temperature without preparation time.
*   **Mortality Reduction:** Breastfeeding dramatically prevents malnutrition and reduces both the Neonatal Mortality Rate (NNMR) and Infant Mortality Rate (IMR). IMR is 5 to 10 times higher among non-breastfed children in developing countries.

---

### **Table: Nutritional Composition Comparison (per 100 ml)**
To understand the physiological advantage of breast milk over animal milk, a basic comparison is necessary:

| Constituent | Human Breast Milk | Cow's Milk | Clinical Impact of Human Milk |
| :--- | :--- | :--- | :--- |
| **Energy (Kcal)** | 65 | 67 | Easily digestible, meets exact infant energy needs. |
| **Protein (g)** | 1.1 | 3.2 | Lower protein = less renal solute load; high in whey, taurine. |
| **Lactose (g)** | 7.4 | 4.4 | High lactose = brain development & calcium absorption. |
| **Fat (g)** | 3.4 | 4.1 | High in PUFAs, essential for nerve myelination. |
| **Calcium (mg)** | 28 | 120 | Lower absolute amount, but exceptionally high bioavailability. |
| **Iron (mg)** | 0.35 | 0.20 | 70% absorption rate (prevents anemia without supplements). |

---

### **Mnemonic to Remember Advantages**
Use the funny and easy-to-remember mnemonic **"BREASTMILK"**:
*   **B** - **B**onding (enhances mother-child emotional tie)
*   **R** - **R**espiratory & GI tract protection (IgA, lysozyme)
*   **E** - **E**conomical, clean, and always at correct temp
*   **A** - **A**sthma and Allergies prevented
*   **S** - **S**pacing of births (Lactational amenorrhea)
*   **T** - **T**eeth and jaw structural development
*   **M** - **M**aternal cancer risk reduced (Breast & Ovarian)
*   **I** - **I**Q increased & **I**nfection protection 
*   **L** - **L**owers PPH risk (Uterine involution via oxytocin)
*   **K** - **K**eeps obesity, hypertension, and diabetes away

---

### **Clinical Relevance**
*Colostrum* (secreted in the first 3-6 days) is known as the baby's "first immunization" because of its dense concentration of anti-infective factors and antibodies (IgA, IgD, IgE, IgG, IgM). Medical officers must promote *Exclusive Breastfeeding (EBF)* for the first 6 months, as the introduction of pre-lacteal feeds (like honey or sugar water) or bottle feeding heavily predisposes the infant to life-threatening diarrheal diseases and botulism.

> [!warning] Diagram Alert
> Flowchart illustrating the physiological pathways of breastfeeding, showing oxytocin release leading to both milk ejection and uterine contraction (preventing PPH), alongside the transfer of IgA to the infant's gut protecting against pathogens.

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
