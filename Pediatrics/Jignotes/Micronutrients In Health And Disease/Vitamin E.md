---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 90
---

# Vitamin E

### Vitamin E (Tocopherol)

**Vitamin E** refers to a group of compounds, primarily tocopherols ($\alpha$, $\beta$, and $\delta$) and tocotrienols. It is an essential fat-soluble vitamin recognized for its potent antioxidant properties. 

#### Functions
*   **Antioxidant property**: It acts as a major lipid-soluble antioxidant, protecting [[Cell Membrane|cell membranes]] and cellular components from oxygen-free radicals and preventing the oxidation of [[Lipid Chemistry\|polyunsaturated fatty acids]] (PUFA).
*   **Cell membrane integrity**: It is critical for the insertion and maintenance of long-chain PUFA within the phospholipid bilayer of cell membranes.
*   **Immunomodulation**: It is involved in regulating the immune response, demonstrating effects such as decreased lymphoproliferation and decreased levels of prostaglandin E2 (PGE2).
*   **Antiplatelet activity**: It has been shown to inhibit platelet adhesion in *in vitro* settings.

#### Metabolism and Absorption
*   **Absorption**: Vitamin E is absorbed throughout the small intestine. Being a fat-soluble vitamin, its absorption is highly dependent on the presence of dietary fat, medium-chain triglycerides (MCTs), [[bile]], and pancreatic secretions.
*   **Transport**: After absorption, it is incorporated into [[chylomicrons]] within the gut and delivered to the liver via the portal circulation.
*   **Distribution**: The liver acts as a central hub, excreting vitamin E into the systemic circulation packaged within [[low-density lipoproteins]] ([[Low Density Lipoprotein|LDL]]) for delivery to peripheral tissues.
*   **Storage**: Red blood cell membranes also play a significant role in transport, holding approximately 20% of the total blood vitamin E content.

> [!warning] Diagram Alert
> Flowchart illustrating the intestinal absorption of Vitamin E, its incorporation into chylomicrons, hepatic transport, and systemic distribution via LDL particles to target tissues

#### Dietary Sources
Endogenous synthesis does not occur; thus, it must be acquired via the diet. Common sources include:
*   Vegetable oils (corn, cottonseed, safflower) and margarine
*   Green leafy vegetables
*   Whole grains, nuts, and seeds
*   [[Milk]] and eggs
*   Oily fish

#### Nutritional Requirements
The requirement for vitamin E increases when the diet has a high content of [[essential fatty acids]]. 
*   **Infants (0-6 months):** 3 mg/day
*   **Infants (6-12 months):** 4 mg/day
*   **Children (1-3 years):** 6 mg/day
*   **Children (4-10 years):** 7 mg/day
*   **Adolescents (11-14 years):** 10 mg/day
*   **Adolescents (>14 years):** 15 mg/day
*   *Note for Preterms*: Preterm infants require higher amounts, approximately 15-20 $\mu$g/day (or 15-25 IU/day). 
*   *Unit Conversion*: 1 mg of tocopherol is equivalent to 1.5 IU of vitamin E activity.

#### Vitamin E Deficiency
Primary dietary deficiency of vitamin E is extremely rare. It almost exclusively affects specific high-risk groups due to malabsorption or prematurity.

**Etiology and High-Risk Groups**
| Age Group | Causes / Risk Factors |
| :--- | :--- |
| **Newborns / Preterm infants** | Limited placental transfer (which predominantly occurs in the 3rd trimester). <br> Infants fed on formula milk that is high in PUFA but low in tocopherol. |
| **Older children** | Fat malabsorption syndromes (e.g., [[cystic fibrosis]], cholestatic liver disease, short bowel syndrome, [[Crohn's disease]]). <br> **[[Abetalipoproteinemia]]**: A genetic defect causing an absence of apolipoprotein B, leading to severe [[Bile Salts\|fat malabsorption]], steatorrhea, and undetectable plasma levels of vitamin E. |

**Clinical Manifestations**
*   **In Preterm Infants:**
    *   **[[Auto-immune hemolytic anemia|Hemolytic anemia]]**: Typically manifests after 4-6 weeks of age. It is caused by oxidative damage to fragile erythrocyte membranes. 
    *   **[[Hereditary Hyperbillirubinemia|Hyperbilirubinemia]]** and **reticulocytosis**.
    *   *Caution*: The administration of iron supplements can generate free radicals and exacerbate hemolysis unless vitamin E is co-administered.
    *   Deficiency contributes to membrane damage and increases the risk of intraventricular hemorrhage, chronic lung disease (bronchopulmonary dysplasia), and [[retinopathy of prematurity]].
*   **In Older Children (Malabsorption):**
    *   **Neurological symptoms**: Progressive [[Inherited Peripheral Neuropathy|peripheral neuropathy]], [[spinocerebellar ataxia]], loss of deep tendon reflexes (DTR), and loss of vibration sense and position sense.
    *   **Ocular symptoms**: Ophthalmoplegia, [[ptosis]], and pigmented retinopathy.
    *   **Muscular**: Muscle weakness and dysarthria.

**Diagnosis**
*   The most commonly used index of nutritional status is the **plasma concentration of alpha-tocopherol**.
*   Serum levels < 0.5 mg/dL strongly indicate a deficiency.

**Treatment and Prevention**
*   **Preterm Infants:** 
    *   **Prophylaxis**: All preterm babies (<34 weeks or birth weight <1500 g) should receive prophylactic vitamin E supplementation to prevent hemolytic anemia and protect against oxygen free radical injury. Some neonatal units give a single intramuscular dose at birth.
    *   **Treatment**: Parenteral vitamin E 20-50 IU/day for 1 week.
*   **Malabsorption Syndromes:** 
    *   Deficiencies respond to large doses of **oral vitamin E** (15-20 mg/kg/day or 20-30 IU/kg/day). 
    *   The **intramuscular route** should be utilized in children with severe [[Chronic Liver Disease|liver disease]] or when the response to oral therapy is inadequate.

#### Hypervitaminosis E
Vitamin E toxicity is relatively uncommon, as it is considered the least toxic among the [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]]. The upper limit of daily intake is 1000 mg/day.
*   **Clinical Features**: Symptoms are generally mild and may include muscle weakness, fatigue, nausea, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] in individuals consuming mega-doses over prolonged periods.
*   **Complications**: A potentially serious complication is that high levels of vitamin E can antagonize the action of **[[Vitamin K|vitamin K]]**, thereby prolonging coagulation and increasing the risk of bleeding.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
