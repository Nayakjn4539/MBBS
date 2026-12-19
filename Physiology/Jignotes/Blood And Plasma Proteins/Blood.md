---
status: pending
tags: []
subject: Physiology
topic: Blood And Plasma Proteins
up: 402
---

# Blood

### General Properties of Blood

Blood is a specialized liquid connective tissue that fills the [[heart]] and the [[blood vessels]] of the cardiovascular system. 
*   **Total Volume:** The normal [[Blood Volume Measurement|blood volume]] in an average adult is 5 to 6 liters, which accounts for approximately 8% of total [[Obesity|body weight]]. 
*   **Major Components:** Blood is divided into two main fractions: the fluid component known as plasma (about 55% of the total volume) and the cellular component known as formed elements (about 45% of the total volume).

> [!warning] Diagram Alert
> representation of a centrifuged blood sample in a test tube showing the distinct separation of plasma at the top buffy coat in the middle and red cell mass at the bottom

### Separation of Blood Components

When blood is collected in a tube treated with an anticoagulant and allowed to settle via centrifugation, three distinct layers become visible,:
1.  **Upper Layer:** Contains plasma, the yellowish fluid portion.
2.  **Middle Layer:** A thin, whitish band called the [[buffy coat]], which separates the plasma from the red cells. The buffy coat contains leucocytes (white blood cells) and [[platelets]]. In certain disease states, abnormal cells can also be identified within this layer.
3.  **Lower Layer:** The red cell mass, which consists almost entirely of packed [[Red Cells|erythrocytes]].

### The Formed Elements (Blood Cells)

In adults, the cellular elements of blood are actively produced in the bone marrow. During fetal development, hematopoiesis also takes place in the liver and [[spleen]]. 

#### 1. Erythrocytes (Red Blood Cells)
*   **Normal Count:** 4.8 to 5.4 million/ÂµL.
*   **Function:** Erythrocytes are primarily responsible for the transport of oxygen from the lungs to peripheral tissues and the transport of carbon dioxide from tissues back to the lungs. 

#### 2. Leucocytes (White Blood Cells)
*   **Normal Count:** 4,000 to 11,000/ÂµL.
*   **Function:** Leucocytes form a powerful defense mechanism, protecting the body against bacterial infections, viral infections, parasitic infections, and tumors.
*   **Classification:** They are broadly divided into granulocytes (containing specific staining granules) and agranulocytes (lacking prominent granules). 

*Mnemonic to remember the relative abundance of Leucocytes from most to least common in peripheral blood:*
**N**ever **L**et **M**onkeys **E**at **B**ananas 
(**N**eutrophils, **L**ymphocytes, **M**onocytes, **E**osinophils, **B**asophils)

#### 3. Thrombocytes (Platelets)
*   **Normal Count:** 150,000 to 450,000/ÂµL.
*   **Structure & Origin:** Platelets are anuclear, disc-shaped cell fragments (1-4 Âµm in diameter) that pinch off from massive bone marrow cells called megakaryocytes.
*   **Function:** They are critical for the formation of the temporary hemostatic plug and coordinate the steps of blood coagulation to prevent blood loss.

| Cell Type | Average Count (per ÂµL) | Approximate Normal Range | Percentage of Total WBCs |
| :--- | :--- | :--- | :--- |
| **Total Leucocytes** | 9,000 | 4,000 - 11,000 | - |
| [[Leukocyte Classification#Neutrophils\|Neutrophils]] | 5,400 | 3,000 - 6,000 | 50 - 70% |
| [[Lymphocytes]] | 2,750 | 1,500 - 4,000 | 20 - 40% |
| [[Monocytes]] | 540 | 300 - 600 | 2 - 8% |
| [[Eosinophil Structure and Function\|Eosinophils]] | 275 | 150 - 300 | 1 - 4% |
| [[Basophils]] | 35 | 0 - 100 | ~0.4% |
| **Erythrocytes** | 5.0 million | 4.8 - 5.4 million | - |
| **Platelets** | 300,000 | 150,000 - 450,000 | - |

### Plasma and Plasma Proteins

Plasma constitutes about 55% of the total blood volume and makes up roughly 5% of total body weight (approximately 3500 mL in a 70-kg adult). It is a complex aqueous solution carrying ions, inorganic molecules, organic nutrients, and waste products. 

**Plasma vs. Serum:**
If whole blood is allowed to clot naturally and the solid clot is extracted, the remaining liquid is called serum. Serum is functionally identical to plasma except that it is completely depleted of [[fibrinogen]] and other [[clotting factors]] (Factors II, V, and VIII) that were consumed in the clot. Additionally, serum has a higher concentration of [[serotonin]] released from the breakdown of platelets during the clotting process.

#### Major Plasma Proteins
The three major categories of [[plasma proteins]] are [[albumin]], globulin, and fibrinogen. 

*   **Maintenance of Oncotic Pressure:** Albumin is the primary protein governing the colloidal osmotic pressure (oncotic pressure) of the blood, dictating fluid shifts between the vasculature and interstitial spaces.
*   **Contribution to Blood Viscosity:** Plasma proteins are responsible for roughly 50% of total blood viscosity. Because of their elongated, fibrillar molecular shape, fibrinogen molecules exert a more profound effect on viscosity than the ellipsoid albumin molecules.
*   **Immunity:** Gamma globulins serve as circulating [[antibodies]] that drive [[humoral immunity]], protecting the body against extracellular pathogens and toxins.
*   **Blood Coagulation:** Various clotting factors, especially fibrinogen and prothrombin, are plasma proteins essential for the blood coagulation cascade.

### Overview of Blood Functions

1.  **Transport:** Distributes inspired oxygen and gastrointestinal nutrients to the tissues, transports carbon dioxide back to the lungs, and carries metabolic wastes to the kidneys for excretion. Blood also ferries [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] from [[Blood|endocrine glands]] to their peripheral target tissues.
2.  **Regulation:** Modulates body temperature by distributing core heat to the skin. Blood proteins and hemoglobin also buffer pH, ensuring tight regulation of acid-base balance.
3.  **Protection:** Leucocytes fight invading organisms, and platelets initiate [[hemostasis]] to preserve vascular integrity.

### Measurement of Blood Fluid Volumes

Clinical and physiological determination of blood compartments relies heavily on the [[indicator dilution principle]].
*   **Plasma Volume:** Evaluated using intravenous dyes that rapidly bind to plasma proteins. The most common agent is Evans blue dye (T-1824). Alternatively, plasma volume can be assessed using serum albumin labeled with radioactive [[iodine]].
*   **Red Cell Volume:** Accurately measured by extracting the patient's red cells, tagging them with a radioactive isotopeâ€”typically the chromium isotope ($^{51}Cr$)â€”and re-injecting them into the circulation to measure dilution.
*   **Total Blood Volume:** Can be mathematically derived if both the plasma volume and the hematocrit (packed cell volume) are known.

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
