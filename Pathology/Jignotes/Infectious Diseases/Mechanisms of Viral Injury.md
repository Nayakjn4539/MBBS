---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 254
---

# Mechanisms of Viral Injury

Viruses are obligate intracellular parasites that must enter and utilize the machinery of the host to survive, leading to various forms of cellular and tissue damage. The mechanisms of viral injury can be broadly classified into direct cytopathic effects, immune-mediated destruction, and cytoproliferative or oncogenic transformations. 

#### 1. Viral Tropism
The predilection of viruses to infect specific cells and spare others is known as viral tropism. This selective tissue injury is primarily determined by two factors:
*   **Presence of Viral Receptors:** Viruses possess surface proteins that bind to specific normal host cell proteins. 
*   **Cell-Lineage Specific Factors:** Certain viruses require specific intracellular environments, such as host [[Cellular Activation#Transcription Factors|transcription factors]] unique to a specific cell lineage, to replicate. 

**Table: Classic Examples of Viral Tropism and Cellular Receptors**

| Virus | Target Host Cell | Host Cell Receptor | Clinical Implication |
| :--- | :--- | :--- | :--- |
| [[Human immunodeficiency virus]] (HIV) | [[T cells]], [[Macrophages]] | CD4, CXCR4 (T cells), CCR5 (Macrophages) | [[Acquired immunodeficiency syndrome]] (AIDS) |
| [[Epstein-Barr virus]] (EBV) | [[B cells]] | Complement receptor 2 (CR2 or CD21) | [[Infectious mononucleosis]], [[Burkitt lymphoma]] |
| JC virus | Oligodendroglial cells (in the CNS) | Requires glial-specific transcription factors | Leukoencephalopathy |

> [!warning] Diagram Alert
> flowchart showing the sequence of viral entry via host receptors, viral replication, and subsequent cellular lysis or transformation

#### 2. Direct Cytopathic Effects
Viruses can directly damage host cells by entering them, hijacking their cellular machinery, and replicating at the cell's expense. This leads to a distinct morphological pattern known as a [[Cytopathic-Cytoproliferative Recation#Cytopathic-Cytoproliferative Reaction|cytopathic-cytoproliferative reaction]].

*   **Viral Aggregates:** Viral replication within cells often produces visible [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] (e.g., seen in infections by herpesviruses or [[adenovirus]]).
*   **Cell Fusion:** Viruses can induce infected cells to fuse, forming multinucleated cells termed polykaryons or syncytia (e.g., seen in infections by [[measles virus]] and herpesviruses).
*   **Cell Lysis:** The overwhelming accumulation of viral particles and the exhaustion of cellular resources frequently result in cell necrosis and cell lysis. 
*   **Blister Formation:** Focal cell damage and lysis in the skin can cause [[Simple diffusion|epithelial cells]] to detach from one another, resulting in the formation of blisters.

> **Mnemonic for Direct Cytopathic Effects:**
> **RIP Lysis**
> **R**eplication (uses host machinery)
> **I**nclusion bodies (viral aggregates)
> **P**olykaryons (cell fusion)
> **Lysis** (cell death and blister formation)

#### 3. Host Immune Response-Mediated Injury
In many viral infections, the tissue damage is not primarily caused by the virus itself, but rather by the host's robust immune response attempting to clear the pathogen. 
*   **Hepatocyte Destruction:** In infections with hepatitis B virus (HBV) and [[Hepatitis C|hepatitis C virus]] (HCV), the virus itself is largely non-cytopathic. 
*   **Immune Clearance:** The injury to the liver is driven by host T cells and [[natural killer cells]] that recognize and kill the infected [[Bilirubin Metabolism|hepatocytes]] in an effort to eliminate the virus. 

#### 4. Cytoproliferative Reactions and Viral Oncogenesis
Instead of killing the host cell, some viruses stimulate cellular proliferation and survival, which can result in benign growths or contribute to the development of malignant neoplasms.
*   **Benign Proliferations:** Infections can cause marked hyperplasia of the epithelium. For example, [[Human Papilloma Virus|human papillomavirus]] (HPV) causes the proliferation of epithelial cells, leading to venereal warts. Similarly, [[poxviruses]] induce the characteristic umbilicated papules of [[molluscum contagiosum]].
*   **Malignant Transformations:** Certain viruses, known as oncogenic viruses, subvert normal cell cycle controls. The persistent chronic inflammation and continuous regeneration triggered by viruses (like HBV and HCV) provide a fertile ground for genomic damage and the eventual development of cancers like [[hepatocellular carcinoma]].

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
