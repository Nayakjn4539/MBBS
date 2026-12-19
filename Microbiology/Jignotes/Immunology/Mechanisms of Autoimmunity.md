---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 391
---

# Mechanisms of Autoimmunity

[[Autoimmunity]] is a clinical condition in which the body's own immunologically competent [[T lymphocytes]] or autoantibodies act against its own self-antigens, resulting in structural or functional tissue damage. Paul Ehrlich originally introduced the concept of autoimmunity, referring to it as "horror autotoxicus". Normally, the immune system does not mount an immune response against its own tissues due to a protective mechanism known as [[immunological tolerance]]. When the mechanisms maintaining this tolerance fail, [[autoimmune diseases]] develop.

> [!warning] Diagram Alert
> flowchart showing the breakdown of immunological tolerance leading to the development of autoreactive T cells, B cells, autoantibodies, and subsequent tissue damage

### 1. Release of Hidden or Sequestered Antigens
Certain self-antigens are anatomically isolated from the developing immune system during fetal life and never encounter [[lymphocytes]] to establish immunological tolerance. If these normally hidden antigens are later released into the circulation due to tissue trauma or infection, the immune system recognizes them as foreign and initiates an immune response.
*   **Lens protein of the eye:** Released following penetrating eye injuries or surgery, leading to autoimmune damage.
*   **Spermatozoa:** Sequestered in the testes; release after vasectomy or trauma can lead to the formation of anti-sperm autoantibodies.
*   **[[Thyroglobulin]]:** Secluded within thyroid follicles; its release can trigger [[Hashimoto Thyroiditis|Hashimoto's thyroiditis]].
*   **Central nervous system antigens:** Protected by the Blood-Brain Barrier; when exposed, can trigger autoimmune diseases like [[multiple sclerosis]].

### 2. Cross-Reacting Foreign Antigens (Molecular Mimicry)
Some foreign microbial antigens share structural similarities with the host's self-antigens. An immune response directed against the infecting microorganism can inadvertently cross-react with the host's own tissues, causing autoimmune damage.
*   **[[Streptococcus pyogenes]]:** The M protein of this bacterium cross-reacts with human myocardium (specifically [[tropomyosin]] and [[myosin]]), leading to [[acute rheumatic fever]] and damage to cardiac valves.
*   **[[Rabies vaccine]] (Sheep brain-derived):** Shares brain-specific antigens with humans, which can induce a cross-reactive immune response causing neuroparalytic complications.

### 3. Antigen Alteration (Neoantigens)
Self-antigens may be biologically, chemically, or physically altered by viral infections, drugs, or irradiation. The modified antigens are no longer recognized as "self" and act as neoantigens, triggering an immune response.
*   **Drug-induced hemolytic anemia:** Drugs can bind to and alter red blood cell membrane proteins, generating new epitopes that stimulate the production of autoantibodies.

### 4. Breakdown of T-Cell Anergy
Under normal circumstances, peripheral cells do not express costimulatory molecules (like the B7 molecule) required for the full activation of [[T cells]]. Without this secondary costimulatory signal, recognition of self-antigens by T cells leads to a state of unresponsiveness called T cell anergy. 
*   However, in the presence of local inflammation or tissue necrosis, normal cells can be induced to express costimulatory molecules.
*   This provides the missing signal to autoreactive T cells, breaking anergy and causing diseases such as multiple sclerosis, [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and [[psoriasis]].

### 5. Failure of Activation-Induced Cell Death (AICD)
To prevent uncontrolled immune reactions, activated autoreactive T cells normally undergo programmed cell death ([[apoptosis]]) through the Fas-Fas ligand pathway. 
*   A failure or defect in the activation-induced cell death mechanism allows these dangerous autoreactive T cells to survive and attack host tissues.
*   This specific breakdown is heavily implicated in the pathogenesis of [[systemic lupus erythematosus]] (SLE).

### 6. T and B Cell Defects
Abnormalities in the regulatory functions of lymphocytes can disrupt tolerance.
*   **[[Helper T cells]] (CD4+):** Enhanced or inappropriate activity can over-stimulate [[B cells]] to produce autoantibodies.
*   **Suppressor T cells / Regulatory T cells:** A deficiency or defect in these cells removes the inhibitory controls on autoreactive clones, leading to uncontrolled autoimmune responses.

### 7. Forbidden Clones
During the embryonic development of the immune system, clones of lymphocytes that are reactive to self-antigens are normally destroyed or suppressed. 
*   If these mutant "forbidden clones" manage to escape destruction and survive into postnatal life, they can proliferate and initiate autoimmune destruction.

---

### Mnemonic for Mechanisms of Autoimmunity
To easily remember the mechanisms that lead to autoimmunity, use the mnemonic **S-C-A-M-P-S**:
*   **S**equestered (Hidden) antigens
*   **C**ross-reacting antigens (Molecular mimicry)
*   **A**ltered self-antigens (Neoantigens)
*   **M**utation / **M**issing apoptosis (Failure of AICD / Forbidden clones)
*   **P**eripheral anergy breakdown
*   **S**uppressor T-cell defects 

### Summary Table of Autoimmune Mechanisms and Associated Diseases

| **Mechanism of Autoimmunity** | **Associated Pathologies / Examples** |
| :--- | :--- |
| **Release of Sequestered antigens** | Sympathetic ophthalmia (from lens protein), Hashimoto's thyroiditis, Post-vasectomy autoimmune orchitis |
| **Molecular mimicry** | Acute rheumatic fever (cross-reaction with Streptococcus pyogenes) |
| **Antigen Alteration** | Drug-induced hemolytic anemia |
| **Breakdown of T cell anergy** | Multiple sclerosis, Rheumatoid arthritis, Psoriasis |
| **Failure of Activation-induced cell death** | Systemic lupus erythematosus (SLE) |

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
