---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 186
---

# Pathophysiology of Rheumatoid Arthritis

**Overview of Autoimmune Dysfunction**
*   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA) is a chronic, immune-mediated inflammatory disease characterized by inappropriate activation of the immune system.
*   Under normal physiological conditions, the immune system reliably differentiates between self and non-self. In RA, this self-tolerance fails, and [[Functions of Blood|white blood cells]] (WBCs) incorrectly identify the synovium (the soft tissue lining the joints) as a non-self target, initiating a continuous and destructive inflammatory attack.

> [!warning] Diagram Alert
> Flowchart illustrating the activation of T-cells and B-cells leading to macrophage recruitment, massive cytokine release, and subsequent joint destruction in the synovial cavity

**Cellular Cascade and Immune Activation**
The pathogenesis of RA is driven by a highly coordinated cellular cascade involving both innate and adaptive immune cells:
1.  **[[T lymphocytes]]:** Activated T cells play a central role in driving the cell-mediated immune response. They migrate into the joint space, where they recruit and activate other immune cells, particularly [[monocytes]] and [[macrophages]].
2.  **Macrophages:** Once activated by T cells, macrophages act as the primary effector cells by secreting massive amounts of destructive chemical mediators into the synovial cavity.
3.  **[[B lymphocytes]]:** These cells drive the humoral immune response. In RA, B cells become inappropriately activated and produce specific autoantibodies, such as rheumatoid factor (RF) and anti-CCP antibodies, which perpetuate chronic inflammation and immune complex deposition.

**Chemical Mediators of Joint Destruction**
The recruited immune cells release highly active chemical mediators that drive the clinical symptoms and structural joint damage characteristic of RA:
*   **Proinflammatory cytokines:** Secreted primarily by activated macrophages, the key cytokines include **tumor necrosis factor-α (TNF-α)**, **[[Cytokines|interleukin-1]] (IL-1)**, and **interleukin-6 (IL-6)**. These specific cytokines are the primary agents responsible for progressive tissue injury, bone erosions, joint destruction, and eventual deformity.
*   **[[Prostaglandins]] (PGs):** The local release of prostaglandins is mainly responsible for the acute, symptomatic signs of inflammation, such as intense joint pain and local swelling.

**Clinical Consequences**
*   The continuous defensive reactions mounted by the immune system cause progressive tissue injury within the joint.
*   This inflammatory milieu ultimately leads to permanent joint damage, significant functional disability, chronic pain, and a heavily reduced quality of life for the patient.

### Pathophysiology-Directed Pharmacotherapy
Understanding the precise pathophysiology of RA directly dictates the pharmacological approach and the use of specific antirheumatic drugs. 

| Pathophysiological Target | Drug Class & Specific Agents | Mechanism & Rationale |
| :--- | :--- | :--- |
| **Prostaglandins** | **NSAIDs** (e.g., [[Diclofenac]], Naproxen) | Decrease local prostaglandin synthesis to effectively reduce joint pain and mild inflammation; they *do not* halt progressive joint destruction. |
| **Tumor necrosis factor-α** | **Biological DMARDs** (e.g., [[Infliximab]], [[Etanercept]], [[Adalimumab]]) | Bind and neutralize circulating TNF-α to actively halt progressive joint damage and tissue erosion. |
| **Interleukin-1** | **Biological DMARDs** (e.g., Anakinra) | Block IL-1 receptors to mitigate cytokine-mediated immune injury within the synovium. |
| **Interleukin-6** | **Biological DMARDs** (e.g., Tocilizumab) | Inhibit IL-6 signaling pathways to suppress systemic and local chronic inflammation. |
| **T lymphocytes** | **T-cell modulating agents** (e.g., Abatacept) | Disrupt T-cell activation and proliferation, halting the downstream recruitment and activation of destructive macrophages. |
| **B lymphocytes** | **B-lymphocyte depleters** (e.g., [[Rituximab]]) | Deplete targeted B cells, significantly reducing the production of rheumatoid factor and other autoantibodies that maintain inflammation. |

**Mnemonic to remember the key pathogenic factors in Rheumatoid Arthritis:**
***T*errible *B*ones *M*ake *C*rying *P*atients**
*   **T** = **T lymphocytes** (Initiate attack and recruit macrophages)
*   **B** = **B lymphocytes** (Produce rheumatoid factor and autoantibodies)
*   **M** = **Macrophages** (Act as the main effector cells)
*   **C** = **Proinflammatory Cytokines** (TNF-α, IL-1, IL-6 drive actual joint destruction)
*   **P** = **Prostaglandins** (Drive pain and swelling)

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
