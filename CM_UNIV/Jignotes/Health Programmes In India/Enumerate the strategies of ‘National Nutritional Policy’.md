---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 242
---

# Enumerate the strategies of ‘National Nutritional Policy’

### **Strategies of the National Nutritional Policy (1993)**

The National Nutrition Policy (1993) approaches the multi-sectoral issue of undernutrition through two broad strategies: **Direct (Short-term) Interventions** and **Indirect (Long-term) Policy Instruments**.

---

### **A. Direct Interventions (Short-Term Strategies)**
These are immediate measures targeting specifically vulnerable groups to combat malnutrition and reduce its severe forms. 

**💡 Mnemonic:** _**V**ery **F**ast **L**ow-cost **M**eals_
*   **V** = **V**ulnerable group interventions
*   **F** = **F**ortification
*   **L** = **L**ow-cost nutritious food
*   **M** = **M**icronutrient deficiency control

**1. Nutrition Interventions for Specially Vulnerable Groups:**
*   _**Expanding the Safety Net:**_ Leveraging the Universal Immunization Programme (UIP), Oral Rehydration Therapy (ORT), and Integrated Child Development Services (ICDS) to improve child survival.
*   _**Improving Growth Monitoring:**_ Increasing the active involvement of mothers in tracking the growth of children in the **0 to 3 years** age group.
*   _**Reaching Adolescent Girls:**_ Preparing them for safe motherhood through ICDS by upgrading home-based skills and providing nutrition and health education.
*   _**Better Coverage of Expectant Women:**_ Enhancing prenatal coverage and supplementary nutrition to reduce the incidence of low birth weight (LBW) babies.

**2. Fortification of Essential Foods:** 
Fortifying regularly consumed items, such as salt with iodine and/or iron, to prevent widespread endemic deficiencies.

**3. Popularization of Low-Cost Nutritious Food:** 
Promoting the production and consumption of inexpensive, indigenous, and locally available nutritious foods, while actively involving women in the process.

**4. Control of Micro-Nutrient Deficiencies:** 
Intensifying targeted prophylactic programs against Vitamin A, Iron, Folic Acid, and Iodine deficiencies among children, pregnant women, nursing mothers, and adolescent girls.

---

### **B. Indirect Policy Instruments (Long-Term Institutional & Structural Changes)**
These strategies aim to create a sustainable socioeconomic environment for improved nutrition over time.

1. **Food Security:** Attaining an aggregate per capita availability of **215 kg/person/year** of food grains.
2. **Improvement of Dietary Pattern:** Shifting agricultural focus to promote the production of nutritionally rich protective foods like pulses, oilseeds, vegetables, and fruits.
3. **Policies for Effecting Income Transfers:**
   *   _**Purchasing Power:**_ Improving the purchasing power of the rural and urban poor via poverty alleviation and employment generation programs.
   *   _**Public Distribution System (PDS):**_ Expanding the PDS to ensure the equitable distribution of essential food articles at reasonable prices.
4. **Land Reforms:** Implementing ceiling laws and tenural reforms to reduce the vulnerability of the landless poor.
5. **Health and Family Welfare:** Integrating nutrition with the "Health for All" program, promoting the small family norm, spacing, and safe motherhood.
6. **Basic Health and Nutrition Knowledge:** Imparting widespread education on wholesome infant-feeding practices and integrating it into school curricula.
7. **Prevention of Food Adulteration:** Strengthening the enforcement machinery to curb food adulteration.
8. **Nutrition Surveillance:** Utilizing the National Nutrition Monitoring Bureau (NNMB) as an early warning system to monitor nutritional status and initiate prompt corrective actions.
9. **Monitoring of Nutrition Programmes:** Ensuring continuous oversight of programs like ICDS via the Food and Nutrition Board.
10. **Research:** Conducting research to identify new varieties of high-nutrition foods that fit within the purchasing power of the poor.
11. **Equal Remuneration for Women:** Strictly enforcing the Equal Remuneration Act to improve women's economic status and purchasing power.
12. **Communication:** Utilizing mass media, electronic, print, and traditional folk media extensively for nutrition education.
13. **Minimum Wage Administration:** Ensuring fair and strictly administered minimum wages.
14. **Community Participation:** Involving local panchayats and communities in the management of nutrition programs.
15. **Education and Literacy:** Focusing aggressively on female literacy, which is a key determinant for better nutritional status.
16. **Improvement of the Status of Women:** Empowering women through employment, education, and socioeconomic security to provide the bedrock for the nation's nutritional interventions.

---

**🩺 Clinical Relevance:**
*   **Targeting the "1000 Days":** Interventions focusing on pregnant women and the 0-3 years age bracket (Direct Strategy 1) are clinically critical for preventing irreversible stunting and optimizing cognitive development. 
*   **Breaking the Anemia Cycle:** The specific inclusion of adolescent girls for Iron-Folic Acid (IFA) supplementation under the policy acts as primordial prevention against future complications like antepartum/postpartum hemorrhage and low birth weight deliveries.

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
