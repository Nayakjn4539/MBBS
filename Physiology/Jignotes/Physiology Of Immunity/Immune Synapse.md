---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 513
---

# Immune Synapse

### Overview of the Immunologic Synapse

The immunologic synapse (or **immune synapse**) is a specialized, transient junction that forms between an [[Antigen Presenting Cells|antigen-presenting cell]] and a T lymphocyte. This structural alignment is critical for precise [[antigen recognition]] and subsequent T cell activation during the adaptive immune response.

> [!warning] Diagram Alert
> junction and protein interactions between an antigen presenting cell and a T cell forming the immunologic synapse

### Structural Components

When an antigen-presenting cell (such as a macrophage or dendritic cell) encounters a T cell, they transiently join together. The synapse is physically composed of central recognition proteins surrounded by supporting structures:

*   **Central Recognition Proteins:** The digested antigen fragment is presented on the surface of the antigen-presenting cell via the [[Major Histocompatibility Complex]] (MHC). This complex is recognized by and binds directly to the T cell receptor (TCR).
*   **Peripheral Proteins:** The central TCR-MHC complex is surrounded by various adhesion molecules and complementary proteins that physically bind the two cells together and provide necessary co-stimulatory signals. 

### The Two-Signal Requirement for T Cell Activation

For a T cell to become fully activated and mount an immune response, the activity at the immunologic synapse must successfully deliver two distinct signals. 

| Signal Type | Source at the Synapse | Primary Function |
| :--- | :--- | :--- |
| **Signal 1** | Binding of the digested [[antigen]] to the T cell receptor | Provides strict antigen specificity for the immune response. |
| **Signal 2** | Joining of the surrounding adhesion molecules and complementary proteins | Provides the necessary co-stimulation to confirm the threat and fully activate the cell. |

> **Mnemonic for T Cell Activation:** 
> **"Two Signals to Tango"**
> *   **1st Step:** **T**arget recognized (TCR binds MHC+Antigen).
> *   **2nd Step:** **A**dhesion confirmed (Co-stimulatory proteins bind). Both steps are required to start the dance (T cell activation).

### Physiological Consequences of Synapse Formation

*   **Successful Activation:** When both Signal 1 and Signal 2 are successfully generated at the immunologic synapse, the T cell is activated. In the case of a naive CD4+ T cell, this activation prompts the cell to produce Interleukin-2 (IL-2), which acts in an autocrine fashion to cause the cell to multiply and form a clone.
*   **Unresponsiveness (Anergy):** If **Signal 1** occurs (the TCR binds the antigen) but **Signal 2** does not (failure of surrounding proteins to join), the T cell is inactivated. It becomes permanently unresponsive to that antigen, a vital mechanism for maintaining immune tolerance and preventing autoimmune reactions.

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
