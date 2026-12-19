---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 193
---

# Rheumatoid Arthritis management

# Pharmacological Management of Rheumatoid Arthritis

The management of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA) focuses on a comprehensive strategy to reduce inflammation, relieve pain, preserve joint function, and prevent progressive articular cartilage damage and bone erosions. The pharmacological approach primarily utilizes three major classes of medications: Nonsteroidal Anti-Inflammatory Drugs (NSAIDs), [[Glucocorticoids]], and Disease-Modifying Antirheumatic Drugs (DMARDs).

### 1. Nonsteroidal Anti-Inflammatory Drugs (NSAIDs)
NSAIDs are utilized as initial or adjunctive therapy to provide rapid symptomatic relief. 
*   **Mechanism of Action:** They act by inhibiting the cyclooxygenase enzyme, thereby reducing the synthesis of [[prostaglandins]] which mediate pain and inflammation in the synovial fluid and joints.
*   **Clinical Role:** They significantly reduce joint pain, swelling, and stiffness. 
*   **Limitation:** They *only* reduce symptoms. They do **not** alter the underlying disease progression or prevent joint deformity. 
*   **Examples:** [[Diclofenac]], [[Ibuprofen]], Naproxen, [[Indomethacin]], and selective COX-2 inhibitors like [[Celecoxib]].

### 2. Glucocorticoids (Corticosteroids)
These act as powerful anti-inflammatory and immunosuppressive agents.
*   **Clinical Role:** Used for rapid suppression of severe inflammation. They are often employed as "bridging therapy" while waiting for the slower-acting DMARDs to take effect, or for managing acute flare-ups of Rheumatoid Arthritis.
*   **Administration:** Can be given orally (e.g., [[Prednisolone]], [[Dexamethasone]]), intravenously, or via intra-articular injection (e.g., Triamcinolone) directly into the affected joint space.
*   **Limitation:** Long-term use is limited by severe adverse effects (e.g., [[osteoporosis]], [[immunosuppression]], glucose intolerance). The dose must be tapered to the lowest effective amount once the initial benefit is achieved.

### 3. Disease-Modifying Antirheumatic Drugs (DMARDs)
DMARDs are the absolute mainstay of RA therapy. Unlike NSAIDs, they treat the root inflammatory process, aiming to induce remission, retard disease progression, and prevent progressive damage to the joints. 

> [!warning] Diagram Alert
> flowchart showing the stepwise pharmacological management of rheumatoid arthritis starting from nsaids and progressing to biological dmards

#### A. Traditional / Nonbiologic DMARDs
These are synthetic chemical compounds, often used as first-line therapy.

*   **[[Methotrexate]] (MTX):** The gold standard and first-line DMARD for RA. 
    *   **Dosing:** Given *once a week* (e.g., 7.5 to 15 mg orally or parenterally). 
    *   **Mechanism:** It acts as an antifolate immunosuppressant drug.
    *   **Clinical Notes:** Clinical benefits are typically seen after 3–4 weeks. It requires concurrent [[Folic Acid|folic acid]] supplementation to minimize toxicity (like oral ulceration and megaloblastic anaemia) and routine monitoring of [[liver function tests]] to watch for [[Alcohol Toxicity\|hepatotoxicity]].
*   **Leflunomide:** A pyrimidine synthesis inhibitor. Used as an alternative or in combination with Methotrexate. It has a very long half-life (2–3 weeks) and requires a loading dose.
*   **[[Sulfasalazine]]:** Often used in mild cases or in combination therapies.
*   **Hydroxychloroquine / [[Chloroquine]]:** Antimalarial drugs with mild DMARD activity. *Exam pearl:* Can cause Bull's eye maculopathy (retinal damage); requires regular ophthalmic exams.
*   **Other older agents:** [[Azathioprine]], [[Cyclophosphamide]], [[Cyclosporine]], [[d-Penicillamine]], and Gold salts (rarely used now due to high toxicity).

> **Mnemonic for Traditional DMARDs:**
> **M**any **S**uper **H**eroes **L**ike **C**uring **R**heumatoid **A**rthritis
> **M**ethotrexate, **S**ulfasalazine, **H**ydroxychloroquine, **L**eflunomide, **C**yclosporine, **R**heumatoid **A**zathioprine

#### B. Biologic DMARDs
These are genetically engineered [[monoclonal antibodies]] or recombinant proteins that target specific [[Cytokines|cytokines]] or cell surface markers responsible for joint damage. They are indicated for patients with moderate-to-high disease activity who have failed traditional DMARDs. 

*   **Tumor Necrosis Factor-alpha (TNF-α) Antagonists:** 
    *   [[Etanercept]]
    *   [[Infliximab]]
    *   [[Adalimumab]]
*   **Interleukin-1 (IL-1) Antagonist:**
    *   Anakinra
*   **T-cell Modulating Agent:**
    *   Abatacept
*   **B-lymphocyte Depleter:**
    *   [[Rituximab]] (Targets the CD20 antigen on [[B Lymphocytes|B-cells]])

*Important Precaution:* Biologics strongly suppress the immune system. Patients must be screened for latent [[Tuberculosis]] and other chronic infections before initiation. 

#### C. Targeted Synthetic DMARDs
*   **Tofacitinib:** A newer oral synthetic agent reserved for severe cases of RA unresponsive to Methotrexate. 
    *   **Mechanism:** It is a Janus kinase inhibitor (specifically JAK-1 and JAK-3), which interferes with the JAK-STAT signaling pathway and DNA transcription, thereby inhibiting the production of [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]].

---

### Summary Table of DMARDs in Rheumatoid Arthritis

| Category | Class/Target | Drug Examples |
| :--- | :--- | :--- |
| **Traditional Nonbiologics** | Antimetabolites / Immunosuppressants | Methotrexate, Leflunomide, Azathioprine, Cyclophosphamide |
| | Antimalarials | Hydroxychloroquine, Chloroquine |
| | Others | Sulfasalazine, d-Penicillamine, Gold salts |
| **Biologic Agents** | TNF-alpha antagonists | Etanercept, Infliximab, Adalimumab, Golimumab |
| | IL-1 Antagonists | Anakinra |
| | T-cell Modulators | Abatacept |
| | B-cell Depleters | Rituximab |
| **Targeted Synthetics** | Janus kinase (JAK) Inhibitors | Tofacitinib |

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
