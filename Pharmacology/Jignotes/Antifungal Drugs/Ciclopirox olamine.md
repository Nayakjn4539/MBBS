---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1082
---

### Ciclopirox Olamine

**Ciclopirox olamine** is a broad-spectrum, topically applied **antifungal agent** with a unique mechanism of action, distinct from other classes of **antifungals** like azoles or polyenes. 

#### Antimicrobial Spectrum
It exhibits potent fungicidal and inhibitory activity against a wide variety of fungal pathogens:
*   **Fungicidal activity:** 
    *   *[[Candida albicans]]*
    *   *Epidermophyton floccosum*
    *   *Microsporum canis*
    *   *Trichophyton mentagrophytes*
    *   *Trichophyton rubrum*
*   **Fungistatic/Inhibitory activity:** 
    *   *[[Malassezia furfur]]*

#### Mechanism of Action
Unlike conventional antifungals that target the **fungal cell membrane** (like ergosterol), **ciclopirox olamine** acts on intracellular targets:
1.  **Chelation:** It chelates **trivalent metal cations** (e.g., $Fe^{3+}$, $Al^{3+}$) within the **fungal cell**.
2.  **Enzyme Inhibition:** By binding these essential ions, it inhibits critical **metal-dependent enzymes**.
3.  **Oxidative Damage:** Specifically, it halts the enzymes responsible for the degradation of **peroxides** within the fungal cell, leading to a toxic accumulation of reactive oxygen species and subsequent fungal cell death.

> [!warning] Diagram Alert
> flowchart showing ciclopirox olamine chelating trivalent metal cations leading to the inhibition of peroxide-degrading enzymes and subsequent toxic accumulation of peroxides in the fungal cell

#### Pharmacokinetics
*   **Penetration:** After topical application, the drug effectively penetrates the **[[epidermis]]** to reach the **dermis**.
*   **Appendage Distribution:** Uniquely, it can penetrate deep into **hair follicles** and **[[sebaceous glands]]**.
*   **Systemic Absorption:** Systemic absorption is extremely low. Even when applied under an occlusive dressing, less than 1.5% of the drug is absorbed into the **systemic circulation**. 
*   **Elimination:** It possesses a short **half-life** ($t_{1/2}$) of approximately 1.7 hours, ensuring that no **systemic accumulation** occurs.

#### Clinical Formulations and Therapeutic Uses
**Ciclopirox olamine** has demonstrated high clinical efficacy, with cure rates ranging from 81% to 94% in various **dermatomycoses** and **candidal infections**. 

| Formulation | Drug Concentration | Therapeutic Indications |
| :--- | :--- | :--- |
| **Cream, Gel, Suspension, Lotion** | 0.77% | **[[Candidiasis-Cutaneous#Cutaneous Candidiasis\|Cutaneous candidiasis]]**, **[[tinea corporis]]** (ringworm), **[[tinea cruris]]** (jock itch), **[[tinea pedis]]** (athlete's foot), and **[[tinea versicolor]]**. |
| **Nail Lacquer** | 8% | **[[Onychomycosis]]** (fungal infection of the nails). |

#### Adverse Effects and Toxicity
*   **Safety Profile:** Outstanding local and systemic safety profile. No systemic or severe topical toxicity has been documented with its use.
*   **Reactions:** It can occasionally cause localized **[[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]]** (e.g., mild burning, irritation, or redness at the application site).

#### Mnemonic for Ciclopirox Olamine
To easily remember the key features, use the mnemonic **METAL**:
*   **M** - *Malassezia* / *[[Microsporum]]* (Target organisms)
*   **E** - *[[Epidermophyton]]* (Target organism)
*   **T** - *[[Trichophyton]]* (Target organism)
*   **A** - **Accumulates peroxides** by chelating trivalent **METALS** (Mechanism of Action)
*   **L** - **Lacquer** formulation for nails (used in **onychomycosis**)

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
