---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 144
---

# Lymphocyte Recirculation

### Overview and Significance
Unlike cells in most solid organs, [[lymphocytes]] and other cells of the immune system are not fixed in particular tissues. Instead, they continuously circulate among lymphoid tissues and other body tissues via the bloodstream and the lymphatic system. 

*   **Continuous Monitoring:** This constant movement promotes continuous immune surveillance throughout the body.
*   **Rapid Response:** It allows circulating lymphocytes to rapidly home to any site of infection or tissue injury.

### Pathway of Lymphocyte Recirculation
Lymphocyte development begins in the primary lymphoid organs (also known as [[central lymphoid organs]]) and progresses as the cells circulate to populate the [[Primary and Secondary Lymphoid Organs#Secondary Lymphoid Organs|secondary lymphoid organs]] (also known as peripheral lymphoid tissues).

> [!warning] Diagram Alert
> flowchart showing the pathway of lymphocyte recirculation from primary lymphoid organs through blood and lymphatics to secondary lymphoid organs and tissues

#### Stages of Migration
1.  **Origin and Maturation:**
    *   [[B cells]] originate and undergo primary maturation within the bone marrow.
    *   [[T cells]] originate in the bone marrow but migrate to the [[thymus]] for their maturation.
2.  **Release into Circulation:** Once matured, these naïve lymphocytes enter the systemic circulation.
3.  **Homing to Secondary Lymphoid Tissues:** Under the influence of specific [[Cytokines|cytokines]] and [[chemokines]], the circulating lymphocytes leave the blood and home to various peripheral lymphoid tissues.
4.  **Continuous Recirculation:** If they do not encounter their specific [[antigen]], they exit the [[lymph nodes]] via efferent lymphatic vessels, return to the venous circulation, and continue the cycle of recirculation indefinitely.

To remember the main secondary lymphoid organs where lymphocytes home, use the mnemonic **SPLAT**:
*   **S** - [[Spleen]]
*   **P** - Peyer patches
*   **L** - Lymph nodes
*   **A** - [[Adenoids]]
*   **T** - Tonsils

| Lymphoid Organ Category | Function in Lymphocyte Lifecycle | Key Examples |
| --- | --- | --- |
| **Primary Lymphoid Organs** (Central) | Site of initial development and maturation of lymphocytes from precursor cells. | Bone marrow, Thymus |
| **Secondary Lymphoid Organs** (Peripheral) | Site where mature lymphocytes home, reside, and encounter foreign antigens. | Lymph nodes, Spleen, Tonsils, Adenoids, Peyer patches |

### Anatomic Segregation in Lymphoid Organs
Once lymphocytes reach the [[peripheral lymphoid organs]], they do not mix randomly. Different classes of lymphocytes are anatomically segregated into distinct zones. This structured compartmentalization ensures that B cells and T cells only interact with each other when properly stimulated by encounters with antigens and other activation signals.

| Lymphocyte Type | Percentage in Peripheral Blood | Location in Lymph Nodes | Location in Spleen | Other Locations |
| --- | --- | --- | --- | --- |
| **[[B lymphocytes]]** | 10–20% | Superficial cortex, germinal centers, and mantle zone | Lymphoid follicles | Mucosa-associated lymphoid tissue (MALT) |
| **[[T lymphocytes]]** | 60–70% | Paracortex | Periarteriolar lymphoid sheaths (PALS) | Scattered in tissues |

### Lymphocyte Activation and Differentiation
During their recirculation, mature lymphocytes that have not yet encountered their specific antigen are termed naïve lymphocytes (or immunologically inexperienced cells). 

*   **Antigen Encounter:** When naïve lymphocytes encounter an antigen (often presented by [[Antigen Presenting Cells|antigen-presenting cells]] like [[macrophages]] or phagocytes within the lymph nodes), they become fully activated.
*   **Differentiation:** Upon activation, these cells stop recirculating randomly, undergo proliferation, and differentiate into:
    *   **Effector cells:** Specialized, active cells that perform the immediate function of eliminating microbes.
    *   **Memory cells:** Long-lived cells that remain in a state of heightened awareness, allowing the host to react rapidly and robustly if the same microbe returns in the future.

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
