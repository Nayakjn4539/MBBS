---
status: pending
tags: []
subject: Physiology
topic: Secretion Of Saliva
up: 621
---

# Mechanism of Salivary Secretion

The formation of saliva is an active, energy-dependent process that occurs within the functional unit of the salivary gland, the salivon. The `salivon`consists of an`acinus (the blind-ended secretory end-piece) and a highly specialized ductal system (comprising `intercalated ducts and `striated ducts).

The mechanism of salivary secretion is classically described by the **Two-Stage Model of Salivary Secretion**.

> [!warning] Diagram Alert
> Two-stage model of salivary secretion showing isotonic primary fluid formation in the acinus and subsequent ionic modification in the striated ducts leading to hypotonic saliva

### Stage 1: Formation of Primary Secretion (Acinar Stage)

The acinar cells are responsible for producing the initial volume of saliva, known as the primary secretion.

- **Composition:** The primary secretion contains organic constituents (like `ptyalin, `mucin, and [[lipase]]) dissolved in a fluid that is nearly isotonic to `plasma and [[extracellular fluid]].
- **Enzyme Release:** Enzymes are synthesized in the rough endoplasmic reticulum, stored in `zymogen granules, and released into the acinar lumen via [[exocytosis]].
- **Ionic Mechanism:**
  1. The basolateral membrane contains the [[Na+-K+ ATPase]] pump and the `Na+-K+-2Cl- symporter, which concentrate $Cl^-$ intracellularly.
  2. Apical `chloride channels open, allowing $Cl^-$ to flow into the acinar lumen.
  3. The accumulation of negatively charged chloride ions in the lumen draws [[sodium]] ($Na^+$) across the "leaky" `tight junctions into the lumen to maintain electrical neutrality.
  4. The resulting osmotic gradient pulls `water directly into the acinar lumen, rendering the primary secretion isotonic.

### Stage 2: Modification of Secretion (Ductal Stage)

As the primary secretion flows through the `intercalated ducts` and `striated ducts`, its ionic composition is heavily modified to produce the final saliva.

- **Reabsorption:** The ductal epithelial cells actively reabsorb `sodium` ($Na^+$) and `chloride ($Cl^-$) from the lumen.
- **Secretion:** The cells actively secrete [[potassium]] ($K^+$) and `bicarbonate ($HCO_3^-$) into the lumen.
- **Water Impermeability:** The crucial feature of the ductal epithelium is its relative impermeability to `water`.
- **Final Tonicity:** Because significantly more $Na^+$ and $Cl^-$ are extracted than $K^+$ and $HCO_3^-$ are added, and water cannot follow the reabsorbed ions, the final salivary secretion becomes highly _hypotonic_ and slightly alkaline.

### Comparison of Primary vs. Secondary Secretion

| Feature                | Primary Secretion (Acini)                     | Final Secretion (Ducts)                                             |
| :--------------------- | :-------------------------------------------- | :------------------------------------------------------------------ |
| **Location**           | `Acinar cells`                                | `Striated ducts` and `intercalated ducts`                           |
| **Tonicity**           | Isotonic (similar to `plasma`)                | Hypotonic                                                           |
| **Water Permeability** | Highly permeable                              | Relatively impermeable                                              |
| **Major Process**      | Secretion of water, enzymes, and electrolytes | Reabsorption of $Na^+$ and $Cl^-$; Secretion of $K^+$ and $HCO_3^-$ |

---

### Flow Rate Dependency of Salivary Composition

The final ionic composition of saliva is highly dependent on the `salivary flow rate.

- **At Resting (Low) Flow Rates:** The primary secretion passes slowly through the ducts. There is ample time for ionic modification. The saliva becomes extremely hypotonic, very low in $Na^+$ and $Cl^-$, and rich in $K^+$.
- **At Stimulated (High) Flow Rates:** The fluid moves rapidly through the ducts. There is less time for the ductal cells to reabsorb $Na^+$ and $Cl^-$ or secrete $K^+$. Consequently, the final saliva more closely resembles the primary isotonic secretion (higher $Na^+$ and $Cl^-$).
- _Note:_ Even at high flow rates, the concentration of `bicarbonate` ($HCO_3^-$) remains high (or even increases) because glandular stimulation actively upregulates ductal bicarbonate secretion.

---

### Regulation of Salivary Secretion

Unlike most other gastrointestinal secretions which are primarily regulated by hormones, salivary secretion is exclusively under neural control by the [[autonomic nervous system]]. Both sympathetic and parasympathetic branches stimulate secretion, though their effects differ significantly.

#### 1. Parasympathetic Innervation (The Primary Driver)

- **Origin:** [[Superior salivatory nucleus]] (CN VII) and `inferior salivatory nucleus (CN IX).
- **Receptors & Mediators:** Release of [[acetylcholine]] (binding to [[muscarinic receptors]]), `substance P, and vasoactive intestinal polypeptide (`VIP).
- **Intracellular Messenger:** Increased intracellular [[calcium]] ($Ca^{2+}$).
- **Secretory Effect:** Produces a copious, watery (serous) saliva that is rich in enzymes.
- **Vascular Effect:** Causes profound `vasodilation of glandular blood vessels (blood flow increases up to 10-fold) via local release of `VIP`and[[bradykinin]] (activated by `kallikrein), facilitating massive fluid secretion.

#### 2. Sympathetic Innervation

- **Origin:** `Superior cervical ganglion.
- **Receptors & Mediators:** Release of [[norepinephrine]] binding to `beta-adrenergic receptors.
- **Intracellular Messenger:** Increased [[cyclic AMP]] (cAMP).
- **Secretory Effect:** Causes a transient increase in secretion, primarily by stimulating the contraction of `myoepithelial cells (which squeeze the acini). It produces a thick, highly viscous saliva rich in `mucin`.
- **Vascular Effect:** Causes `vasoconstriction which ultimately decreases glandular blood flow and can lead to a dry mouth sensation ([[xerostomia]]) during acute stress.

> **Mnemonic for ANS Control of Saliva:**
>
> - **P**arasympathetic = **P**lenty of **P**rofoundly watery saliva (Rest and Digest).
> - **S**ympathetic = **S**canty, **S**ticky, **S**yrupy saliva (Fight or Flight).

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
