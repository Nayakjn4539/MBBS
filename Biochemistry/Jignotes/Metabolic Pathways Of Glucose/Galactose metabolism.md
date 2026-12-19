---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 325
---

# Galactose metabolism

### Overview of Galactose Metabolism

[[Galactose]] is a monosaccharide primarily derived from the digestion of the disaccharide [[lactose]] (milk sugar) in the diet, catalyzed by the intestinal enzyme lactase. While it is not an essential dietary nutrient—since it can be synthesized endogenously from [[glucose]]—it plays a crucial role in cellular functions. Galactose is rapidly converted to glucose mainly in the liver, and the ability to perform this conversion is sometimes used as a liver function test.

**Functions of Galactose in the Body:**
*   Synthesis of [[glycoproteins]] and [[glycolipids]].
*   Synthesis of [[glycosaminoglycans]] (GAGs).
*   Synthesis of [[cerebrosides]] (e.g., in the brain).
*   Synthesis of lactose in lactating mammary glands.

### Absorption and Transport
Galactose is absorbed from the intestinal lumen into the mucosal cells by secondary active transport via the [[SGLT\|SGLT-1]] (sodium-dependent glucose cotransporter 1). It shares this transporter with glucose and competes for absorption. Once inside the enterocyte, it exits into the portal circulation via facilitated diffusion down its concentration gradient using the [[Glucose Transporters|GLUT-2]] transporter.

> [!warning] Diagram Alert
> Flowchart showing the absorption of Galactose via SGLT-1 on the luminal side and exiting via GLUT-2 into the portal circulation.

### The Leloir Pathway (Major Metabolic Pathway)
The conversion of galactose to glucose intermediates occurs via a three-step pathway known as the Leloir pathway. 

**1. Phosphorylation of Galactose:**
*   **Enzyme:** Galactokinase
*   **Reaction:** Galactose + ATP → Galactose 1-phosphate + ADP
*   Unlike glucose, galactose is phosphorylated at the 1-carbon position. This step traps galactose inside the cell. 

**2. Formation of UDP-Galactose:**
*   **Enzyme:** Galactose 1-phosphate uridyltransferase (GALT)
*   **Reaction:** Galactose 1-phosphate + [[Glycogenesis 1|UDP-glucose]] ↔ [[Fructose and Galactose Metabolism|UDP-galactose]] + Glucose 1-phosphate
*   In this exchange reaction, galactose displaces the glucose moiety on UDP-glucose. 

**3. Epimerization to UDP-Glucose:**
*   **Enzyme:** UDP-hexose 4-epimerase
*   **Reaction:** UDP-galactose ↔ UDP-glucose
*   This reversible reaction allows the newly formed UDP-glucose to either participate in another uridyltransferase reaction or be routed to [[glycogenesis]] (glycogen synthesis). 
*   Because this reaction is freely reversible, cells can synthesize UDP-galactose from glucose even on a galactose-free diet, which is critical for making structural glycolipids and glycoproteins.

**Fate of Glucose 1-Phosphate:**
The glucose 1-phosphate generated in step 2 is isomerized to glucose 6-phosphate by the enzyme phosphoglucomutase. It can then enter [[glycolysis]], [[gluconeogenesis]], or be dephosphorylated to free glucose in the liver.

> [!warning] Diagram Alert
> Metabolic flowchart of the Leloir Pathway showing Galactose converting to Galactose 1-phosphate, reacting with UDP-Glucose to form UDP-Galactose and Glucose 1-Phosphate, and eventually entering glycolysis.

### Alternative Pathway: Polyol (Sorbitol) Pathway
When galactose levels are highly elevated (as seen in metabolic disorders), an alternative pathway becomes significant:
*   **Enzyme:** Aldose reductase
*   **Reaction:** Galactose + NADPH + H⁺ → Galactitol (Dulcitol) + NADP⁺
*   **Clinical Significance:** Galactitol is an osmotically active sugar alcohol. It cannot easily diffuse out of cells and accumulates in the lens of the eye, drawing water in and causing cataracts.

### Clinical Correlates: Galactosemia
[[Galactosemia]] is a group of autosomal recessive inborn errors of metabolism caused by enzyme deficiencies in the galactose metabolic pathway.

| Disorder / Type | Deficient Enzyme | Biochemical Accumulation | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **Classic Galactosemia (Type I)** | Galactose 1-phosphate uridyltransferase (GALT) | Galactose 1-phosphate, Galactose, Galactitol | Severe presentation in the 1st week of life: [[Chronic Liver Disease\|hepatomegaly]], [[jaundice]], cirrhosis, vomiting, lethargy, failure to thrive, mental retardation, and oil-drop cataracts. High risk of *E. coli* neonatal sepsis. Premature ovarian failure in females. |
| **Non-classical Galactosemia (Type II)** | Galactokinase | Galactose, Galactitol | Generally mild and benign. Primary manifestation is early-onset congenital cataracts due to galactitol buildup. |
| **Type III Galactosemia** | UDP-hexose 4-epimerase | UDP-galactose, Galactose 1-phosphate | Rare. Can range from a benign, localized asymptomatic form to a severe systemic form resembling Classic Galactosemia. |

**Diagnosis & Management of Classic Galactosemia:**
*   **Laboratory Findings:** Elevated blood galactose, presence of reducing sugars in urine (Benedict's test positive) but negative urine glucose oxidase test. 
*   **Treatment:** Immediate and strict elimination of lactose and galactose from the diet. Breast milk must be strictly avoided and substituted with lactose-free infant formulas.

> **Mnemonic for Classic Galactosemia Symptoms:**
> **"GALACTIC"**
> **G** - **G**rowth failure (failure to thrive)
> **A** - **A**bnormal liver (Hepatomegaly/Jaundice)
> **L** - **L**enticular opacities (Cataracts)
> **A** - **A**minoaciduria
> **C** - **C**ognitive impairment (Mental retardation)
> **T** - **T**oxic levels of Galactose 1-P
> **I** - **I**nfections (*E. coli* sepsis)
> **C** - **C**irrhosis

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
