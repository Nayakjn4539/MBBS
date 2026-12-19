---
status: pending
tags: []
subject: Microbiology
topic: Antimicrobials
up: 99
---

# Antimicrobial action - Anti Microbial Agents that act on cell membrane

### Antimicrobial Agents Acting on the Cell Membrane

**Overview of Mechanism**
The [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] and fungal cell membrane act as highly selective osmotic barriers essential for cellular survival. Antimicrobial agents that target these structures alter the physical and chemical properties of the membrane. This leads to the leakage of essential intracellular ions and metabolites, ultimately causing cell death. Because human cells also possess [[Cell Membrane|cell membranes]], drugs directly disrupting membrane architecture often have a narrower therapeutic index and higher toxicity (e.g., nephrotoxicity) compared to cell wall inhibitors, though they remain critical for severe or multidrug-resistant infections.

> [!warning] Diagram Alert
> illustration showing the lipid bilayer of bacterial and fungal cell membranes highlighting the specific binding sites for polymyxins, daptomycin, polyenes, and azoles

#### 1. Antibacterial Agents
These agents primarily target the lipid components of the bacterial cell membrane, creating pores or channels that disrupt the [[membrane potential]] and osmotic balance.

*   **Polymyxins (e.g., [[Polymyxin B]], [[Colistin]]):**
    *   *Mechanism:* Act as cationic detergents. They bind to the lipid A portion of lipopolysaccharide (LPS) and disrupt both the outer membrane and inner membrane of the gram-negative cell wall.
    *   *Spectrum:* Bactericidal specifically against gram-negative bacteria (e.g., *[[Pseudomonas aeruginosa]]*, *[[Escherichia coli]]*, *[[Gram Negative Bacilli infections#Acinetobacter baumannii|Acinetobacter baumannii]]*).
*   **[[Daptomycin]]:**
    *   *Mechanism:* A cyclic lipopeptide that inserts its lipid tail into the bacterial cell membrane in a calcium-dependent manner. This forms channels that cause rapid depolarization of the membrane potential, halting DNA, RNA, and protein synthesis.
    *   *Spectrum:* Bactericidal against resistant gram-positive bacteria, including *Methicillin-resistant Staphylococcus aureus* (MRSA) and *Vancomycin-resistant enterococci* (VRE).
*   **Gramicidin:**
    *   *Mechanism:* Forms ion-conducting pores across the lipid bilayer, leading to a catastrophic loss of intracellular potassium and disruption of cellular concentration gradients.
    *   *Spectrum:* Highly toxic systemically; restricted to topical use for superficial infections caused by gram-positive cocci and [[Bacterial Classification#Gram-Negative Cocci|gram-negative cocci]].

**Table: Summary of Antibacterial Membrane Disruptors**

| Antibacterial Class/Drug | Mechanism of Action | Clinical Indications / Spectrum |
| :--- | :--- | :--- |
| **Polymyxins** | Disrupts outer and inner membranes via LPS binding | Severe gram-negative infections |
| **Daptomycin** | Forms channels, depolarizes membrane potential | Severe gram-positive infections (MRSA, VRE) |
| **Gramicidin** | Forms unselective ion pores in the membrane | Topical use for superficial bacterial skin infections |

#### 2. Antifungal Agents
Fungal membranes contain [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] instead of the cholesterol found in mammalian cells, providing a selective and specific target for antifungal therapy.

*   **[[Polyenes]] (e.g., [[Amphotericin B]], [[Nystatin]], Hamycin):**
    *   *Mechanism:* Bind directly to ergosterol molecules in the fungal cell membrane, forming structural pores. These pores alter membrane permeability, allowing massive leakage of intracellular ions (especially potassium) and causing fungal cell death.
    *   *Spectrum:* Amphotericin B is used systemically for severe, life-threatening systemic mycoses. Nystatin is used topically for [[Candidiasis-Cutaneous#Cutaneous Candidiasis|cutaneous candidiasis]] and oral thrush.
*   **[[Azoles]] (e.g., [[Ketoconazole]], [[Fluconazole]], [[Itraconazole]]):**
    *   *Mechanism:* Competitively inhibit the fungal cytochrome P450 enzyme 14-alpha-demethylase, which blocks ergosterol synthesis. The depletion of ergosterol and accumulation of toxic sterol precursors severely compromise the integrity and fluidity of the fungal cell membrane.
    *   *Spectrum:* Broad-spectrum antifungal use for both superficial fungal infections and systemic fungal infections.

**Table: Summary of Antifungal Membrane Agents**

| Antifungal Class | Mechanism of Action | Clinical Indications / Spectrum |
| :--- | :--- | :--- |
| **Polyenes** | Bind directly to ergosterol, forming pores | Systemic mycoses, Candida infections |
| **Azoles** | Inhibit ergosterol synthesis via enzyme blockade | Broad range of fungal infections |

---

### Mnemonic to Remember Cell Membrane Acting Agents

**"Poly Daps Gram's Phone & Azoles"**
*   **Poly** = **Polymyxins** (Acts on Gram-negative bacterial membranes) / **Polyenes** (Acts on fungal membranes)
*   **Daps** = **Daptomycin** (Depolarizes Gram-positive bacterial membranes like MRSA/VRE)
*   **Gram's** = **Gramicidin** (Forms pores, topical use for cocci)
*   **Phone** = **Amphotericin B** (A major polyene antifungal)
*   **Azoles** = **Azoles** (Inhibits synthesis of fungal membrane ergosterol)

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
