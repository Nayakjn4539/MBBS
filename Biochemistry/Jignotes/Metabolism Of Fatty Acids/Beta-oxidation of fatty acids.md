---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 354
---
### Beta-Oxidation of Fatty Acids

[[Beta-oxidation]] is the principal pathway for the catabolism of [[fatty acids]]. It involves the sequential removal of two-carbon units (in the form of Acetyl-CoA) from the carboxyl end of the fatty acyl chain. The oxidation occurs specifically at the beta-carbon (C3), hence the name. 

**Site of Occurrence:**
*   **Organelles:** Predominantly in the [[mitochondria]] (short, medium, and long-chain fatty acids) and partially in [[peroxisomes]] (very-long-chain fatty acids).
*   **Tissues:** Liver, skeletal muscle, [[cardiac muscle]], and adipose tissue. It does *not* occur in the brain (fatty acids cannot efficiently cross the blood-brain barrier) or [[Red Cells|erythrocytes]] (lack mitochondria).

---

### Components Needed for Beta-Oxidation
*   **Substrates:** Free fatty acids
*   **Energy source:** [[Adenosine Triphosphate|ATP]] (required for initial activation)
*   **Coenzymes/Cofactors:** Coenzyme A (CoA-SH), NAD+, FAD
*   **Transport molecules:** Carnitine

---

### Preparative Steps

Before beta-oxidation can occur, the fatty acid must be activated and transported into the mitochondrial matrix.

#### 1. Activation of Fatty Acids (in Cytosol)
Free fatty acids are metabolically inert and must be converted to an active form called Acyl-CoA.
*   **Enzyme:** Acyl-CoA synthetase (also known as Thiokinase).
*   **Reaction:** Fatty Acid + ATP + CoA-SH $\rightarrow$ Acyl-CoA + AMP + PPi.
*   **Energetics:** This step utilizes the equivalent of **2 ATP molecules** because ATP is cleaved into AMP and pyrophosphate (PPi), and PPi is subsequently hydrolyzed by pyrophosphatase, driving the reaction forward.

#### 2. Transport of Acyl-CoA (The Carnitine Shuttle)
Long-chain Acyl-CoA cannot directly pass through the inner mitochondrial membrane. It requires a specialized transport system known as the Carnitine shuttle. (Note: Short and medium-chain fatty acids can cross directly without carnitine).
*   **Step A:** Carnitine palmitoyltransferase-I (CPT-I), located on the outer mitochondrial membrane, transfers the acyl group from CoA to carnitine, forming Acylcarnitine. **(This is the rate-limiting step).**
*   **Step B:** Carnitine-acylcarnitine translocase situated in the inner mitochondrial membrane shuttles Acylcarnitine into the matrix while simultaneously transporting free carnitine back out.
*   **Step C:** Carnitine palmitoyltransferase-II (CPT-II) on the inner mitochondrial membrane transfers the acyl group back to a mitochondrial CoA, reforming Acyl-CoA and releasing free carnitine.

> [!warning] Diagram Alert
> Diagram showing the Carnitine Shuttle mechanism, illustrating CPT-I, the translocase, and CPT-II across the inner and outer mitochondrial membranes

---

### Steps of Beta-Oxidation

Once inside the mitochondrial matrix, Acyl-CoA undergoes a repeating cycle of four sequential reactions. Each cycle shortens the fatty acid chain by two carbons, releasing one molecule of Acetyl-CoA.

**Mnemonic to remember the sequence of reactions:**
*â€œ**O**h, **H**ave **O**ther **C**hocolates!â€*
1.  **O**xidation
2.  **H**ydration
3.  **O**xidation
4.  **C**leavage

#### 1. First Oxidation
*   **Reaction:** Acyl-CoA is oxidized to form *trans*-$\Delta^2$-enoyl-CoA.
*   **Enzyme:** Acyl-CoA dehydrogenase.
*   **Coenzyme:** Requires FAD, which is reduced to FADH2 (yields 1.5 ATP via the [[Electron Transport Chain]]).

#### 2. Hydration
*   **Reaction:** Water is added across the double bond of *trans*-$\Delta^2$-enoyl-CoA to form L-$\beta$-hydroxyacyl-CoA.
*   **Enzyme:** Enoyl-CoA hydratase.

#### 3. Second Oxidation
*   **Reaction:** L-$\beta$-hydroxyacyl-CoA is oxidized to form $\beta$-ketoacyl-CoA.
*   **Enzyme:** $\beta$-hydroxyacyl-CoA dehydrogenase.
*   **Coenzyme:** Requires NAD+, which is reduced to [[NADH]] + H+ (yields 2.5 ATP via the ETC).

#### 4. Cleavage (Thiolysis)
*   **Reaction:** $\beta$-ketoacyl-CoA is cleaved by the addition of a free Coenzyme A molecule, yielding one molecule of Acetyl-CoA and an Acyl-CoA that is two carbons shorter than the original.
*   **Enzyme:** Thiolase (Acyl-CoA acetyltransferase).

*The shortened Acyl-CoA re-enters the cycle until the entire chain is broken down into Acetyl-CoA units.*

> [!warning] Diagram Alert
> Flowchart of the 4 steps of Beta-Oxidation (Oxidation, Hydration, Oxidation, Cleavage) showing the generation of FADH2, NADH, and Acetyl-CoA

---

### Energetics of Beta-Oxidation (Example: Palmitic Acid)

Palmitic acid is a 16-carbon saturated fatty acid. 
*   **Number of cycles:** (16/2) - 1 = **7 cycles**
*   **Products:** 8 Acetyl-CoA, 7 FADH2, 7 NADH

| Source | Calculation (Modern ATP yields) | ATP Produced |
| :--- | :--- | :--- |
| **7 FADH2** | 7 $\times$ 1.5 ATP | 10.5 ATP |
| **7 NADH** | 7 $\times$ 2.5 ATP | 17.5 ATP |
| **8 Acetyl-CoA** | 8 $\times$ 10 ATP (via [[Citric Acid Cycle\|TCA cycle]]) | 80 ATP |
| **Total Gross ATP** | | **108 ATP** |
| **Activation Cost** | Minus 2 ATP equivalents | **- 2 ATP** |
| **Net ATP Yield** | | **106 ATP** |

*(Note: Older textbooks may calculate using 2 ATP per FADH2 and 3 ATP per NADH, yielding 129 net ATP. The modern consensus uses P/O ratios of 1.5 and 2.5, resulting in 106 net ATP).*

---

### Regulations of Beta-Oxidation

Beta-oxidation is strictly regulated to ensure it only occurs when energy is required, preventing a futile cycle with [[Lipogenesis|fatty acid synthesis]].

1.  **Malonyl-CoA Inhibition (The Gateway Control):**
    *   Malonyl-CoA, the first intermediate in fatty acid synthesis, is a potent allosteric inhibitor of Carnitine palmitoyltransferase-I (CPT-I).
    *   During the fed state, active synthesis of Malonyl-CoA blocks fatty acid entry into mitochondria, completely halting $\beta$-oxidation.
2.  **Hormonal Regulation (Insulin/Glucagon ratio):**
    *   **Fed State (High Insulin):** Promotes the formation of Malonyl-CoA, inhibiting $\beta$-oxidation. Promotes fatty acid storage as triacylglycerol.
    *   **Fasting State (High Glucagon/Epinephrine):** Activates [[hormone-sensitive lipase]] in adipose tissue, releasing free fatty acids. Decreases Malonyl-CoA levels, lifting the inhibition on CPT-I and stimulating $\beta$-oxidation.
3.  **Energy Charge (ATP/ADP ratio & NADH/NAD+ ratio):**
    *   High levels of ATP and NADH (high energy charge) inhibit $\beta$-hydroxyacyl-CoA dehydrogenase and thiolase, slowing down the pathway.

---

### Defects and Associated Disorders

#### 1. MCAD Deficiency (Medium-Chain Acyl-CoA Dehydrogenase Deficiency)
*   **Pathology:** The most common inborn error of fatty acid oxidation. Prevents the oxidation of fatty acids with 6 to 10 carbons.
*   **Clinical Features:** Presents with **hypoketotic hypoglycemia** (tissues deplete glucose rapidly because they cannot use fats, and the liver cannot produce ketone bodies). Associated with [[Sudden Infant Death Syndrome]] (SIDS).
*   **Laboratory Findings:** Accumulation of medium-chain dicarboxylic acids in urine (dicarboxylic aciduria), absence of ketone bodies.
*   **Treatment:** Avoid prolonged fasting; frequent high-carbohydrate meals.

#### 2. Carnitine Deficiency
*   **Pathology:** Can be primary (transporter defect) or secondary (liver disease, malnutrition, hemodialysis).
*   **Clinical Features:** Impaired transport of long-chain fatty acids into mitochondria leads to muscle weakness, cardiomyopathy, and hypoketotic hypoglycemia.

#### 3. Jamaican Vomiting Sickness
*   **Pathology:** Caused by ingestion of the unripe Ackee fruit, which contains the toxin Hypoglycin.
*   **Mechanism:** Hypoglycin irreversibly inhibits short and medium-chain Acyl-CoA dehydrogenase.
*   **Clinical Features:** Severe [[Hypoglycemia in neonate|hypoglycemia]], violent vomiting, convulsions, coma, and death.

#### 4. Zellweger Syndrome (Cerebrohepatorenal Syndrome)
*   **Pathology:** A peroxisomal biogenesis disorder where functional peroxisomes are absent.
*   **Mechanism:** Leads to an inability to perform beta-oxidation of very-long-chain fatty acids (VLCFA).
*   **Clinical Features:** Accumulation of VLCFAs in the brain and liver, causing severe neurological deficits, hepatomegaly, and early death.

---

### Significance of Beta-Oxidation

*   **Massive Energy Yield:** It provides the highest energy yield per gram among all macronutrients (vital for cardiac muscle and resting skeletal muscle).
*   **Fuel During Fasting:** Functions as the primary fuel source during fasting or starvation, sparing glucose for dependent tissues like the brain and erythrocytes.
*   **Support for Gluconeogenesis:** Supplies the necessary ATP and NADH required to drive [[gluconeogenesis]] in the liver. (Additionally, the product Acetyl-CoA acts as an allosteric activator of pyruvate carboxylase).
*   **Precursor for Ketogenesis:** Excess Acetyl-CoA produced during high rates of $\beta$-oxidation in the liver is diverted into the synthesis of [[ketone bodies]] (acetoacetate and $\beta$-hydroxybutyrate), providing an alternative fuel for the brain during prolonged starvation.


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
