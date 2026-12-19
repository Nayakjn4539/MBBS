---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 188
---

# HIV infection of Non T-Cell

### HIV Infection of Non-T Cells

While the depletion of CD4+ T cells is the hallmark of [[HIV  AIDS|HIV]] infection and [[Acquired Immunodeficiency Syndrome]] (AIDS), the infection of non-T cells, specifically [[Macrophages]], [[Monocytes]], and [[Dendritic cells]], plays a pivotal role in the viral life cycle and disease pathogenesis. 

#### Role of Macrophages and Monocytes
The number of tissue Macrophages infected by HIV greatly exceeds the number of infected blood Monocytes. In certain tissues, such as the lungs and brain, 10% to 50% of Macrophages can be infected.

*   **Portals of Infection:** More than 90% of acute HIV infections are initiated by M-tropic strains (R5 virus strains). These strains utilize CCR5 receptors (beta-chemokine receptors) present on Monocytes, Macrophages, and memory T cells to gain entry into the host.
*   **Viral Factory and Reservoir:** Unlike T cells, which are often lysed by the virus, Macrophages are relatively resistant to the cytopathic effects of HIV. They act as a safe haven and viral factory, providing a site for continued viral replication and serving as a major reservoir for viral persistence, especially in the late phases of the disease when CD4+ T cells are depleted.
*   **Vehicles for Dissemination:** Infected monocytes act as "Trojan horses," carrying HIV from the peripheral blood to various organs and tissues throughout the body, including the [[Central Nervous System]].
*   **Functional Defects in Uninfected Cells:** Even uninfected Monocytes in an HIV-positive patient exhibit significant functional abnormalities. These defects have profound consequences for host defense and include:
    *   Impaired microbicidal activity
    *   Decreased chemotaxis
    *   Decreased secretion of Interleukin-1 (IL-1)
    *   Inappropriate secretion of Tumor Necrosis Factor (TNF)
    *   Poor capacity to present antigens to T cells.

#### Role of Dendritic Cells
Dendritic cells are crucial for initiating immune responses but are subverted by HIV to facilitate its spread.

*   **Mucosal Langerhans Cells:** Located in the mucosal epithelia, [[Langerhans Cell Histiocytosis|Langerhans cells]] capture the virus at the site of entry and transport it to the regional [[lymph nodes]]. Once in the lymphoid tissues, they pass the virus to CD4+ T cells through direct cell-to-cell contact.
*   **Follicular Dendritic Cells:** Located in the germinal centers of lymph nodes, infected Follicular dendritic cells do not get destroyed but instead become a massive reservoir of HIV infection. This infection causes massive enlargement of follicle centers and accounts for the clinical manifestation of persistent generalized lymphadenopathy.

#### Central Nervous System (CNS) Involvement
Neurological manifestations are a significant cause of morbidity in [[AIDS]], and the CNS is a major target for HIV infection.

*   **Microglial Cells:** Microglia, which belong to the macrophage lineage, are the predominant cell types infected by HIV in the brain. The infection is brought to the brain by infiltrating infected monocytes.
*   **Other Glial Cells:** Astrocytes and oligodendrocytes can also be directly infected.
*   **Indirect Neuronal Damage:** Neurons themselves are **not** invaded by HIV. The neurologic deficit (such as HIV-associated neurocognitive disorder or AIDS-dementia complex) is caused indirectly. It is mediated by viral products (like soluble gp120) and soluble factors (such as [[Nitric oxide]], IL-1, TNF, and IL-6) released by infected Microglia and Macrophages.

#### Summary of Non-T Cell Targets

| Cell Type | Primary Role in HIV Pathogenesis | Receptors Utilized |
| :--- | :--- | :--- |
| **Macrophages/Monocytes** | Portal of entry (M-tropic strains), persistent viral reservoir, transport vehicle to CNS and other organs | CD4, CCR5 |
| **Langerhans cells** | Initial capture of virus at mucosal surfaces and transport to lymph nodes | CD4, CCR5 |
| **Follicular dendritic cells** | Major viral reservoir in lymph nodes, contributing to generalized lymphadenopathy | CD4, CCR5 |
| **Microglial cells** | Primary infected cells in the CNS, release toxic cytokines causing indirect neuronal damage | CD4, CCR5 |

> [!warning] Diagram Alert
> flowchart showing the sequence of HIV entering via mucosal Langerhans cells, transported to lymph nodes, infecting CD4+ T cells, and disseminating via monocytes to the CNS to infect microglia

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
