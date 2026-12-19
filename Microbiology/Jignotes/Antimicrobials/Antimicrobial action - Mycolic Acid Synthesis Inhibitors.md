---
status: pending
tags: []
subject: Microbiology
topic: Antimicrobials
up: 97
---

# Antimicrobial action - Mycolic Acid Synthesis Inhibitors

### Mycolic Acid Synthesis Inhibitors

#### Overview of Mycolic Acid

- Mycolic acid is a crucial, long-chain fatty acid component of the `cell wall in [[Mycobacterium tuberculosis]].
- It forms the outermost layer of the mycobacterial cell envelope, conferring very low permeability and protecting the bacterium from the entry of most `antibiotics.
- The presence of a high content of mycolic acids is directly responsible for the characteristic `acid-fastness of mycobacteria, which allows them to resist decolorization by dilute mineral acids.

#### Prototype Drug: Isoniazid (INH)

- **Mechanism of Action**: [[Isoniazid]] specifically inhibits the biosynthesis of `mycolic acid`, effectively halting the construction of the protective mycobacterial cell wall.
- **Spectrum of Activity**: Highly active against and specific to `Mycobacterium tuberculosis`.
- **Clinical Indications**: It is a first-line drug used globally for the treatment of active [[Tuberculosis]] as well as the primary drug for the management of `Latent TB.

> [!warning] Diagram Alert
> flowchart showing the activation of prodrug isoniazid by catalase-peroxidase enzyme (KatG) and its subsequent inhibition of mycolic acid synthesis via Enoyl ACP reductase (InhA)

#### Drug Activation and Target Sites

`Isoniazid` functions as a _prodrug_ and must be enzymatically altered within the bacterial cell to exert its antimicrobial effects.

1.  **Activation**: The drug is processed into its active metabolites by the mycobacterial `catalase-peroxidase enzyme.
2.  **Primary Target**: Once activated, the drug targets enzymes responsible for constructing the cell envelope, primarily `Enoyl ACP reductase.

#### Mechanisms of Antimicrobial Resistance

Resistance in tubercle bacilli develops due to spontaneous point mutations in the genome of _Mycobacterium tuberculosis_.

| Resistance Mechanism            | Associated Gene | Consequence                                                                                                                                         |
| :------------------------------ | :-------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| Alteration of activating enzyme | `katG gene      | Mutated `catalase-peroxidase enzyme` fails to process `Isoniazid` into its active metabolite, rendering the drug harmless to the bacteria.          |
| Alteration of target site       | `inhA gene      | Mutation alters `Enoyl ACP reductase`, preventing the activated drug from binding to its target.                                                    |
| Compensatory mutation           | `AhpC gene      | Mutations in `Alkyl hydroperoxide reductase compensate for the loss of catalase-peroxidase activity, protecting the bacteria from oxidative stress. |

**Mnemonic** to remember the specific genes responsible for `Isoniazid` resistance:
**"Kat** is **Inh**ibited by **A**pples"

- **Kat** = `katG gene` (Catalase-peroxidase)
- **Inh** = `inhA gene` (Enoyl ACP reductase)
- **A** = `AhpC gene` (Alkyl hydroperoxide reductase)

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
