---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1147
---
# Maraviroc

**Maraviroc** is a potent medication utilized in the management of [[Human Immunodeficiency Virus]] ([[HIV  AIDS|HIV]]) infection. It belongs to a specialized class of antiretroviral drugs known as entry inhibitors (or fusion inhibitors), which act by preventing the virus from gaining access to the interior of host immune cells. 

#### Drug Classification
* **Class:** Entry inhibitor / Fusion inhibitor
* **Subclass:** CCR5 receptor antagonist
* **Therapeutic Application:** Antiretroviral therapy (ART) for HIV-1 infection

#### Mechanism of Action
Unlike most antiretrovirals that target viral enzymes (like reverse transcriptase or protease), Maraviroc exerts its effect by targeting a host cell receptor. 
* **Target Binding:** It acts as a negative allosteric modulator (NAM) of the CCR5 chemokine receptor.
* **Receptor Location:** The CCR5 chemokine receptor is predominantly located on the surface of human [[macrophages]] and CD4+ T cells.
* **Inhibition of Viral Entry:** By binding to the CCR5 receptor allosterically, it changes the receptor's conformation. This blocks the vital interaction between the HIV outer envelope protein gp120 and the CCR5 chemokine receptor.
* **Result:** Without this lock-and-key interaction, the viral envelope cannot fuse with the host cell membrane, effectively neutralizing the fusion and entry of HIV into the target immune cells.

> [!warning] Diagram Alert
> mechanism of action of the HIV entry inhibitor maraviroc blocking gp120 binding to CCR5

#### Clinical Indications
* Used as a component of combination antiretroviral therapy for the treatment of HIV-1 infection.
* Specifically indicated for patients whose viral strains are verified to use the CCR5 chemokine receptor for cellular entry (CCR5-tropic HIV-1). *Note: It is ineffective against CXCR4-tropic or dual/mixed-tropic HIV strains.*

#### Key Pharmacological Highlights
| Feature | Details |
| :--- | :--- |
| **Drug Target** | Host cell CCR5 chemokine receptor |
| **Mechanism type** | Negative allosteric modulator |
| **Inhibited Viral Component** | HIV outer envelope protein gp120 |
| **Protected Host Cells** | CD4+ T cells, macrophages |
| **Clinical role** | Multi-drug regimens for HIV-1 |

#### Easy to Remember Mnemonic
**MARA**viroc stops HIV from **MAR**ching in!
* **M**acrophage **A**nd **R**eceptor **A**ntagonist: Reminds you that it targets the CCR5 chemokine receptor on macrophages and T-cells.
* ends in **-viroc**: **VI**ral **R**eceptor **O**ccupation by **C**CR5 blockade.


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
