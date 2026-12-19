---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1345
---

# Anti-Seborrheics

Anti-seborrheic agents are pharmacological treatments directed at managing seborrhea and [[seborrheic dermatitis]], which are common dermatological conditions characterized by excessive sebaceous gland activity, erythema, scaling, and flaking (often exacerbated by *Malassezia* fungal overgrowth and localized inflammation).

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of seborrheic dermatitis and the specific targets of different anti-seborrheic drug classes

### Classification of Anti-Seborrheic Drugs

Anti-seborrheic therapies can be broadly classified based on their primary mechanism of action into three major categories:
1.  **[[Keratolytics]]**: Promote the softening and shedding of the horny layer of the skin to reduce scaling.
2.  **Antifungals**: Target fungal colonization associated with the condition.
3.  **Antiproliferative Agents** and **Anti-inflammatory Agents**: Reduce epidermal cellular turnover and local inflammatory responses.

#### 1. Keratolytics and Related Agents
*   **Salicylic Acid**:
    *   **Mechanism of Action:** Acts as a potent keratolytic agent by solubilizing the intercellular cement of the stratum corneum, which directly promotes the desquamation of horny skin layers.
    *   **Therapeutic Uses:** Effective in reducing scaling and plaque formation in seborrheic dermatitis. It is widely incorporated into medicated shampoos and topical solutions. It is also a mainstay in the treatment of [[acne vulgaris]] and [[psoriasis]].
*   **Resorcinol**:
    *   **Properties:** Possesses mild keratolytic, antiseptic, and anti-seborrheic actions. It is frequently combined with other dermatological agents (like sulfur) for enhanced efficacy in treating scaling scalp conditions.
*   **[[Sulfur]]**:
    *   **Properties:** Exhibits mild keratolytic, fungicidal, and bactericidal activities. Frequently combined with salicylic acid in soaps and shampoos to treat dandruff and seborrhea.

#### 2. Antifungals
*   **[[Ketoconazole]]**:
    *   **Mechanism of Action:** A broad-spectrum azole antifungal that inhibits the synthesis of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] by interfering with the fungal cytochrome P450 enzyme (14-alpha-demethylase). This disrupts the structural integrity of the fungal cell membrane, leading to cell death.
    *   **Therapeutic Uses:** Used topically (as creams, foams, gels, and shampoos) as a first-line agent to reduce the colonization of lipophilic yeasts (*Malassezia spp.*) that are known to drive the inflammatory response in seborrheic dermatitis.

#### 3. Antiproliferative and Anti-inflammatory Agents
*   **Coal Tar**:
    *   **Mechanism of Action:** Possesses antiproliferative, keratoplastic, and mild anti-inflammatory properties. It suppresses epidermal DNA synthesis and reduces rapid cellular turnover.
    *   **Therapeutic Uses:** Incorporated into topical preparations (shampoos, lotions, creams) for the management of seborrheic dermatitis and psoriasis. 
*   **Corticosteroids**:
    *   **Mechanism of Action:** Bind to intracellular glucocorticoid receptors to modulate gene transcription, thereby exerting potent anti-inflammatory, antiproliferative, and immunosuppressive effects.
    *   **Therapeutic Uses:** Low-potency agents (e.g., [[hydrocortisone]], desonide) are applied to the face, scalp, and flexures to rapidly control erythema and pruritus during acute inflammatory flares of seborrheic dermatitis.
    *   **Adverse Effects:** Chronic or inappropriate use can lead to skin atrophy, striae, [[folliculitis]], and periorificial dermatitis. Their application should typically be limited to short durations (e.g., $\le$ 2–3 weeks).

### Summary Table of Anti-Seborrheic Agents

| Drug Class | Examples | Primary Mechanism in Seborrhea |
| :--- | :--- | :--- |
| **Keratolytics** | Salicylic acid, Resorcinol | Promotes shedding of the stratum corneum; reduces thick scaling |
| **Antifungals** | Ketoconazole | Inhibits ergosterol synthesis; eliminates fungal drivers (*Malassezia*) |
| **Keratoplastics** | Coal Tar, Sulfur | Reduces cellular proliferation and minimizes flaking |
| **Anti-inflammatories** | Topical Corticosteroids | Decreases local immune response, erythema, and pruritus |

### Mnemonic for Topical Anti-Seborrheic Drugs
*To easily remember the common topical treatments used for Seborrhea and severe dandruff:*
**"K**eep **S**calp **C**lean, **R**eally **S**uper **C**lear**"**
*   **K** - **Ketoconazole**
*   **S** - **Salicylic acid**
*   **C** - **Coal tar**
*   **R** - **Resorcinol**
*   **S** - **Sulfur**
*   **C** - **Corticosteroids**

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
