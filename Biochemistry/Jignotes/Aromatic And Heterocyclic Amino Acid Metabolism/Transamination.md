---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 511
---

# Transamination

## Overview
Transamination is the crucial first step in the catabolism of most amino acids. It involves the transfer of an **alpha-amino group** from an alpha-amino acid to an alpha-keto acid. This reversible exchange results in the formation of a new [[amino acid]] and a new keto acid, without the liberation of free [[ammonia]]. 

## Enzymes and Coenzymes
* **Enzymes:** The reaction is catalyzed by a family of enzymes known as aminotransferases (or [[Alanine transaminase|transaminases]]). These enzymes are localized in both the [[cytosol]] and [[mitochondria]] of cells throughout the body (predominantly in the liver, kidney, heart, and brain).
* **Coenzyme:** All transaminases absolutely require pyridoxal phosphate (PLP), the active coenzyme form of [[vitamin B6]] (pyridoxine). 

## Mechanism of Action
The reaction operates via a **Ping-Pong Bi Bi mechanism** involving a series of intermediate steps:
1. The incoming amino acid binds to the active site and donates its amino group to pyridoxal phosphate.
2. This forms an intermediate Schiff base (where the internal aldimine changes to an external aldimine).
3. The original amino acid departs as a newly formed alpha-keto acid, leaving the amino group behind on the coenzyme to form pyridoxamine phosphate.
4. An incoming alpha-keto acid binds to the enzyme, accepts the amino group from pyridoxamine phosphate, and departs as a newly synthesized amino acid.

> [!warning] Diagram Alert
> mechanism of transamination showing the transfer of amino group and role of pyridoxal phosphate

## Salient Features
* **Reversibility:** The equilibrium constant for most transamination reactions is near 1.0, making the reactions freely reversible. This allows transaminases to function in both **amino acid degradation** (funneling nitrogen for excretion) and **amino acid biosynthesis** (forming non-essential amino acids from metabolic intermediates).
* **The Obligate Pair:** [[Glutamic acid|Glutamate]] and alpha-ketoglutarate serve as the obligate amino and keto acid pair in almost all transamination reactions. Transaminases collect amino groups from various amino acids and transfer them to alpha-ketoglutarate, thereby producing glutamate.
* **Transdeamination:** The glutamate generated serves as a centralized collection point for amino nitrogen. It subsequently undergoes oxidative deamination via glutamate dehydrogenase to release toxic ammonia which is then fed into the [[Urea Cycle|urea cycle]]. This coupled two-step process is known as transdeamination.
* **Non-alpha Amino Groups:** Transamination is not strictly restricted to alpha-amino groups. For example, the delta-amino group of ornithine is transaminated to form glutamate-gamma-semialdehyde.

## Exceptions: Amino Acids that Do Not Undergo Transamination
While most amino acids participate in transamination, there are four notable exceptions that directly undergo other pathways of deamination.

* **Mnemonic:** To remember the amino acids that bypass transamination, think: **"Please Leave The House!"**
  * **P**lease = [[Proline]]
  * **L**eave = [[Lysine]]
  * **T**he = [[Threonine]]
  * **H**ouse = Hydroxyproline

## Transamination in Aromatic and Heterocyclic Amino Acid Metabolism
When discussing the metabolism of aromatic and heterocyclic amino acids specifically, transamination plays several distinct roles:

### 1. Tyrosine (and Phenylalanine)
* [[Tyrosine]] (which is derived from the essential amino acid [[phenylalanine]]) undergoes transamination as the first major step of its degradation.
* **Reaction:** Tyrosine is transaminated to p-hydroxyphenylpyruvate (PHPPA).
* **Enzyme:** Tyrosine transaminase (requires PLP and [[Vitamin C|ascorbic acid]]).
* **Clinical Correlate:** A deficiency in tyrosine transaminase leads to Tyrosinemia Type II (also known as Richner-Hanhart syndrome), characterized by hyperkeratotic plaques on the soles and palms, and corneal ulcers.

### 2. Tryptophan
* While the major catabolic fate of [[tryptophan]] is the kynurenine-anthranilate pathway, it can also undergo a minor transamination pathway.
* **Reaction:** Tryptophan undergoes transamination to form indolepyruvate, which can then be reduced to indolelactic acid or decarboxylated to indoleacetic acid.

### 3. Histidine
* Unlike most amino acids, the main catabolic pathway for [[histidine]] *bypasses* initial transamination. Instead, it undergoes **non-oxidative deamination** via the enzyme histidase to form urocanate (and eventually formiminoglutamate or FIGLU).

## Clinical Significance of Aminotransferases
Aminotransferases are normally intracellular enzymes. Elevated plasma levels reliably indicate cellular damage and lysis (e.g., from physical trauma, viral infection, or toxicity), leading to enzyme spillage into the bloodstream.

| Enzyme | Alternative Name | Clinical Diagnostic Value |
| :--- | :--- | :--- |
| **[[Alanine transaminase\|Alanine aminotransferase]] (ALT)** | Serum glutamate pyruvate transaminase (SGPT) | Highly specific for liver damage (e.g., [[Acute viral Hepatitis\|viral hepatitis]], toxic hepatitis). |
| **[[Aspartate transaminase\|Aspartate aminotransferase]] (AST)** | Serum glutamate oxaloacetate transaminase (SGOT) | Elevated in [[Myocardial Infarction)\|myocardial infarction]], muscle damage, and [[Chronic Liver Disease\|liver disease]]. |

* *Clinical Note:* In conditions like [[alcoholic liver disease]], the AST:ALT ratio is characteristically > 2.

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
