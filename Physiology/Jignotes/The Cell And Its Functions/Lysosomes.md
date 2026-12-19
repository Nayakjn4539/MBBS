---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 20
---

# Lysosomes

### Definition and Origin
Lysosomes are vesicular, membrane-bound organelles that act as the primary intracellular digestive system of the cell. They are often referred to as the **"suicidal bags"** or **"residual bodies"** of the cell. 
*   **Origin:** They are formed by budding from the [[Golgi apparatus]].
*   **Distribution:** They are present in almost all eukaryotic cells **except red blood cells (RBCs)**. They are especially prominent and abundant in [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]] (where they appear as azurophilic cytoplasmic granules).
*   **Marker Enzyme:** The specific marker for lysosomal activity is **[[acid phosphatase]]**.

### Structure and Properties
*   **Lipid Bilayer:** The organelle is enclosed by a single, specialized lipid bilayer membrane that protects the rest of the cell from the harsh digestive enzymes contained within.
*   **Acidic Interior:** The interior of the lysosome is highly acidic (pH of approximately 5.0), compared to the surrounding [[cytosol]] (pH ~ 7.2).
*   **Proton Pump:** This acidic environment is maintained by an **H+-ATPase** (proton pump) located on the lysosomal membrane, which actively pumps protons (H+) from the cytosol into the lysosome against their electrochemical gradient.

### Classification of Lysosomes
Depending on their stage of activity and contents, lysosomes are classified into four types:
1.  **Primary Lysosome**: Newly formed vesicles budding directly from the Golgi apparatus. They contain inactive enzymes and have not yet engaged in any digestive activity.
2.  **Secondary Lysosome (Heterophagosome)**: Formed by the fusion of a primary lysosome with a phagosome (a vesicle containing engulfed extracellular material). This is where active digestion of foreign matter occurs.
3.  **Autophagosome (Autophagic Vacuole)**: Formed when a primary lysosome fuses with a vesicle containing the cell's own damaged organelles or intracellular components destined for destruction.
4.  **Residual Body**: After the digestive process is complete, undigestible waste materials are left behind. These remnants are housed in residual bodies, which are eventually expelled from the cell via [[exocytosis]] or retained as lipofuscin granules in aging cells.

> [!warning] Diagram Alert
> Formation of primary lysosome, secondary lysosome, and phagolysosome showing cellular digestion

### Lysosomal Enzymes
The enzymes housed within lysosomes are collectively termed **acid hydrolases** because they function optimally in an acidic environment and use water to cleave chemical bonds. Over 50 different hydrolytic enzymes have been identified. 

| Enzyme Category | Substrate Degraded |
| :--- | :--- |
| **Cathepsins** | Proteins and polypeptides |
| **Ribonuclease** | RNA |
| **Deoxyribonuclease** | [[DNA]] |
| **Glycosidases** | Complex carbohydrates (glycosides, polysaccharides) |
| **Lipases & Esterases** | Lipids |
| **Phosphatases** | Phosphate esters |
| **Arylsulfatases** | Sulfate esters |
| **Collagenase** | Collagen |

### Physiological Functions
*   **Heterophagy (Intracellular Digestion):** Digestion of extracellular materials taken up by the cell through [[endocytosis]] or [[Phagocytosis|phagocytosis]] (e.g., bacteria, food particles). 
*   **[[Autophagy]]:** Destruction and recycling of the cell's own damaged or obsolete organelles (e.g., older mitochondria). This process is highly upregulated during cellular starvation, allowing the cell to harvest energy from its own non-vital proteins for survival.
*   **Autolysis:** Programmed cell death ([[apoptosis]]) or tissue regression (e.g., involution of the uterus after pregnancy). The lysosomal membrane ruptures, releasing acid hydrolases that digest the entire cell ("suicidal bags").
*   **Killing of Infective Organisms:** In neutrophils and macrophages, lysosomes merge with phagosomes containing bacteria to form a phagolysosome, effectively killing and degrading the pathogen.
*   **Fertilization:** The **acrosome** on the head of a spermatozoa is a giant, specialized lysosome containing hydrolytic enzymes (like hyaluronidase). It plays a crucial role in digesting the investments around the ovum to facilitate fertilization.

### Applied Physiology and Clinical Significance

#### 1. [[Lysosomal Storage Diseases]]
These are congenital, inherited metabolic disorders caused by the genetic absence or defect of specific [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]]. This leads to the pathological accumulation (storage) of partially degraded cellular materials inside the lysosomes, eventually interfering with normal cellular function and causing multi-organ damage (often involving hepatosplenomegaly and severe neurological deficits). The accumulated material often presents morphologically as [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]].

| Disease | Specific Enzyme Deficiency | Unique Clinical Features |
| :--- | :--- | :--- |
| **[[Tay-Sachs disease]]** | Hexosaminidase A | Mental retardation, macrocephaly, hyperacusis in infants, "cherry-red" spot on macula |
| **[[Gaucher disease]]** | Acid beta-glucosidase (Glucocerebrosidase) | Hepatosplenomegaly, skeletal dysplasia, bone crises |
| **[[Niemann-Pick disease]]** | Sphingomyelinase | Mental retardation, seizures, lung failure, hepatosplenomegaly |
| **[[Lysosomal Storage Diseases\|Fabry disease]]** | Alpha-galactosidase A | Cutaneous angiokeratomas, hypohidrosis, peripheral neuropathy |
| **Hurler disease** | Alpha-L-iduronidase | Mental retardation, coarse facies (gargoylism), cardiovascular involvement |
| **[[Pompe disease]]** | Acid alpha-glucosidase | Severe myocardiopathy, muscular hypotonia |

*Mnemonic for Tay-Sachs:* "**T**ay-**S**achs lacks **H**exosaminidase **A**"

#### 2. I-Cell Disease (Inclusion-Cell Disease)
*   **Defect:** Absence of the enzyme phosphotransferase in the Golgi apparatus.
*   **Pathogenesis:** Due to this absence, a critical targeting tag (**mannose-6-phosphate**) is not added to newly synthesized lysosomal enzymes. 
*   **Consequence:** The enzymes are mistakenly secreted outside the cell instead of being routed to the lysosomes. The lysosomes become engorged with undigested cellular debris, forming massive intracellular inclusion bodies. 

#### 3. Chediak-Higashi Syndrome
*   **Defect:** Mutation in the **LYST gene** (Lysosomal Trafficking Regulator).
*   **Pathogenesis:** Results in defective fusion of phagosomes with lysosomes, leading to the formation of giant, non-functional lysosomes.
*   **Consequence:** Patients suffer from severe, recurrent bacterial infections (due to defective phagolysosomes in neutrophils), albinism, and progressive neurologic dysfunction.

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
