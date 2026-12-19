---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 452
---
# COX - 2

### [[COX - 2|Cyclooxygenase-2]] (COX-2) in Prostaglandin Synthesis

Cyclooxygenase (COX), also known as prostaglandin H synthase (PGHS), is the key bifunctional enzyme responsible for the oxidative cyclization of [[arachidonic acid]] into prostaglandin H2 (PGH2). PGH2 serves as the immediate precursor for the synthesis of various prostanoids, including prostaglandins, [[prostacyclin]] (PGI2), and [[thromboxanes]]. 

The COX enzyme exists in two distinct isoenzymes: COX-1 and COX-2. While COX-1 is generally expressed constitutively for homeostatic functions, COX-2 is highly inducible and serves as the primary driver of pathologic [[inflammation]].

> [!warning] Diagram Alert
> Flowchart demonstrating the cyclooxygenase pathway: from membrane phospholipids to arachidonic acid, and its subsequent conversion via COX-1 and COX-2 into various prostanoids, highlighting the specific sites of enzyme inhibition by NSAIDs, selective COX-2 inhibitors, and corticosteroids

---

### Key Characteristics of COX-2

*   **Enzyme Classification**: COX-2 has both cyclooxygenase and peroxidase catalytic domains.
*   **Expression**: It is an inducible enzyme. Its expression is typically low in resting cells but is rapidly upregulated at sites of inflammation and cell proliferation. 
*   **Cellular Location**: Predominantly expressed in activated [[macrophages]], [[monocytes]], smooth muscle cells, [[Mechanisms maintining Fluidity of Blood|endothelial cells]], and neurons.
*   **Inducers**: Synthesis of COX-2 is stimulated by pro-inflammatory signals, including [[Cytokines|cytokines]] (like [[Cytokines\|interleukin-1]]), [[Septic Shock\|endotoxin]]/bacterial lipopolysaccharide (LPS), tumor promoters, platelet-activating factor (PAF), and mitogens.
*   **Physiologic and Pathologic Role**: It mediates the classic signs of inflammation (pain, heat, redness, swelling) and generates the [[fever]] associated with infection.

---

### Comparison: COX-1 versus COX-2

| Feature | COX-1 (PGHS-1) | COX-2 (PGHS-2) |
| :--- | :--- | :--- |
| **Expression** | Constitutive (basal levels present constantly) | Inducible (upregulated during stress/disease) |
| **Primary Tissues** | Gastric mucosa, [[platelets]], vascular endothelium, [[kidney]] | Activated macrophages, monocytes, [[Mechanisms maintining Fluidity of Blood\|endothelium]], smooth muscle |
| **Primary Function** | Physiologic homeostasis (protects gastric mucosa, maintains [[Renal Function Tests\|renal function]], regulates [[Platelets\|platelet aggregation]]) | Pathologic responses (inflammation, pain, fever, cellular proliferation) |
| **Response to [[Glucocorticoids]]** | Not inhibited at the transcriptional level | Gene transcription is completely inhibited |

*Mnemonic to remember COX roles: **COX-1** protects the **tum** (stomach), **COX-2** brings the **hum** (heat/inflammation).*

---

### Inhibitors of COX-2

Pharmacological inhibition of COX-2 is the cornerstone for managing inflammatory pain. 

#### 1. Glucocorticoids (e.g., [[cortisol]], prednisone, betamethasone)
*   **Mechanism**: Act as powerful anti-inflammatory agents by completely inhibiting the *transcription* of the COX-2 gene. 
*   They also inhibit phospholipase A2 (preventing the initial release of arachidonic acid).

#### 2. Traditional NSAIDs (Non-Steroidal Anti-Inflammatory Drugs)
*   Examples: [[Aspirin#Aspirin|Aspirin]], [[ibuprofen]], [[indomethacin]], phenylbutazone, naproxen.
*   **Mechanism**: Inhibit both COX-1 and COX-2 by binding to the active site. Aspirin uniquely causes irreversible inhibition by covalently acetylating a specific serine residue (Serine 530) in the active site.
*   **Drawbacks**: By inhibiting the constitutive COX-1, traditional NSAIDs reduce protective gastric prostaglandins, leading to severe gastrointestinal side effects like [[peptic ulcers]] and [[Upper GI bleeding|gastrointestinal bleeding]].

#### 3. [[Selective COX-2 Inhibitors]] (Coxibs)
*   Examples: [[Celecoxib]] (Celebrex), Rofecoxib (Vioxx), Valdecoxib (Bextra).
*   **Structural Basis for Selectivity**: The active site of COX-2 is very similar to COX-1, but features a smaller [[valine]] amino acid at residue 523 (where COX-1 has a larger [[isoleucine]]). This substitution creates a larger, accessible hydrophobic side-pocket in COX-2. Coxibs are custom-designed bulky molecules that fit into and block this specific COX-2 pocket, avoiding COX-1.
*   **Clinical Goal**: To provide potent anti-inflammatory and analgesic relief without destroying the mucosa-sparing prostaglandins produced by COX-1 in the stomach.

---

### The Cardiovascular Risk of Selective COX-2 Inhibitors

Despite their gastrointestinal safety, highly selective COX-2 inhibitors (like Rofecoxib and Valdecoxib) were withdrawn from the market due to a significant increase in [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]]. 

**Biochemical Mechanism of Toxicity:**
1.  **Vascular Endothelium**: Under normal conditions, endothelial cells utilize COX-2 to synthesize prostacyclin (PGI2), a potent vasodilator that *inhibits* platelet aggregation.
2.  **Platelets**: Platelets exclusively express COX-1 to synthesize thromboxane A2 (TXA2), a potent vasoconstrictor that *promotes* platelet aggregation and clotting.
3.  **The Imbalance**: Administering a selective COX-2 inhibitor heavily suppresses the anti-thrombotic prostacyclin (PGI2) from the endothelium but leaves the pro-thrombotic thromboxane A2 (TXA2) from platelets completely unopposed. 
4.  **Result**: This tips the biochemical scale heavily in favor of platelet aggregation and vasoconstriction, leading to highly increased risks for thrombus formation and [[Cardiovascular Diseases|cardiovascular disease]].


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
