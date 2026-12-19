---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 74
---
# Isoleucine

### Overview of Isoleucine
Isoleucine is an aliphatic, branched-chain amino acid (BCAA) that plays a critical role in human physiology. It is one of the standard amino acids used in the synthesis of proteins and cannot be synthesized by the human body, making it a strict [[Amino Acid|essential amino acid]]. 

Due to its hydrocarbon side chain, isoleucine is highly hydrophobic and is typically found buried in the interior of folded globular proteins. Metabolically, it stands out because its carbon skeleton can contribute to the synthesis of both glucose and ketone bodies.

### Biochemical Classification & Properties

| Classification Category | Isoleucine Characteristic |
| :--- | :--- |
| **Side Chain Structure** | Aliphatic, branched-chain amino acid |
| **Polarity** | Nonpolar amino acid (hydrophobic) |
| **Nutritional Requirement** | Essential amino acid |
| **Metabolic Fate** | Both glucogenic amino acid and ketogenic amino acid |
| **End Products of Catabolism** | Acetyl CoA and Succinyl CoA (via Propionyl CoA) |

### Metabolism of Isoleucine
Unlike most amino acids, which are catabolized in the liver, the initial degradation of isoleucine (along with other BCAAs like [[leucine]] and [[valine]]) occurs primarily in extrahepatic tissues, particularly within skeletal muscle. 

1. **Transamination:** 
   The initial step involves the removal of the $\alpha$-amino group by branched chain amino acid transaminase. This reversible reaction transfers the amino group to $\alpha$-ketoglutarate, forming glutamate and the corresponding $\alpha$-keto acid of isoleucine, known as $\alpha$-keto-$\beta$-methylvalerate.
2. **Oxidative Decarboxylation:**
   The resulting $\alpha$-keto acid undergoes an irreversible oxidative decarboxylation catalyzed by the branched chain ketoacid dehydrogenase complex. This is the committed rate-limiting step of BCAA catabolism and requires five critical coenzymes: Thiamine pyrophosphate (TPP), FAD, NAD+, Lipoic acid, and Coenzyme A. 
3. **Dehydrogenation, Hydration, and Thiolysis:**
   Following decarboxylation, the subsequent specific steps for isoleucine include dehydrogenation (catalyzed by crotonase), hydration, and finally thiolysis (catalyzed by $\beta$-ketothiolase). 
4. **Terminal Products:**
   The ultimate cleavage yields two key products:
   *   **Acetyl CoA**: Enters the pathway of [[ketogenesis]] (ketogenic fate).
   *   **Propionyl CoA**: Converts to methylmalonyl CoA and eventually to Succinyl CoA, which enters the [[citric acid cycle]] or serves as a precursor for [[gluconeogenesis]] (glucogenic fate).

> [!warning] Diagram Alert
> flowchart showing the catabolic pathway of isoleucine from transamination to the terminal formation of acetyl CoA and propionyl CoA

### Associated Metabolic Disorders

#### [[Maple Syrup Urine Disease]] (MSUD)
Maple syrup urine disease is a rare autosomal recessive metabolic disorder caused by a deficiency in the branched chain ketoacid dehydrogenase complex.
*   **Pathogenesis:** The enzyme block prevents the normal decarboxylation of BCAAs. This leads to toxic accumulations of isoleucine, leucine, valine, and their respective $\alpha$-keto acids in the blood, [[cerebrospinal fluid]], and urine. 
*   **Clinical Presentation:** Manifests in the neonatal period (typically 3-5 days after birth) with feeding difficulties, vomiting, severe [[metabolic acidosis]], lethargy, and seizures. Patients frequently display alternating hypertonia and [[Lower Motor Neurons|hypotonia]] (described as a "boxing or kicking" movement) and severe [[Somatotropes|intellectual disability]] if untreated. A pathognomonic sign is the characteristic odor of maple syrup or burnt sugar in the urine.
*   **Diagnostic Findings:** 
    *   Marked elevation of BCAAs in the plasma. Notably, the presence of **alloisoleucine** (an abnormal stereoisomer of isoleucine) in the blood is a highly specific marker.
    *   Positive DNPH test (Dinitrophenylhydrazine test) and Rothera's test indicating the presence of urinary ketoacids.
    *   Tandem mass spectrometry serves as the gold-standard screening technique.
*   **Management:** Lifelong dietary restriction of isoleucine, leucine, and valine. In specifically responsive variants of the disease, high-dose supplementation of [[Vitamin B1|thiamine]] is administered.

### Useful Mnemonics

*   **To remember the Essential Amino Acids (including Isoleucine):**
    **"PVT TIM HALL"**
    *   **P**henylalanine, **V**aline, **T**hreonine
    *   **T**ryptophan, **I**soleucine, **M**ethionine
    *   **H**istidine, **A**rginine, **L**ysine, **L**eucine
    *(Alternative: **MeTT VIL PHLY** - Methionine, Threonine, Tryptophan, Valine, Isoleucine, Leucine, Phenylalanine, Lysine)*.

*   **To remember the Amino Acids that are BOTH Glucogenic and Ketogenic:**
    **"PITT"**
    *   **P**henylalanine
    *   **I**soleucine
    *   **T**yrosine
    *   **T**ryptophan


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
