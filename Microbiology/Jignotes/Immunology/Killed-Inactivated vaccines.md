---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 408
---

# Killed-Inactivated vaccines

# Killed Vaccines / Inactivated Vaccines

### Preparation and Principles

- **Method of Inactivation:** These vaccines are prepared by killing or inactivating `microorganisms using physical or chemical agents such as heat, `phenol, `formalin, `alcohol, or `beta propiolactone.
- **Irradiation:** Ultraviolet irradiation is generally not recommended for inactivating viruses due to the risk of `multiplicity reactivation.
- **Preservatives:** Formulations are often preserved in `phenol`, N-merthiolate, or `alcohol`.
- **Replication:** The killed pathogen does not multiply within the `human host. Thus, the generated `immune response is entirely dependent on the initial antigen content provided in the `vaccine.

### Immunological Response

- **Humoral Immunity:** Strongly stimulates antibody-mediated immunity, predominantly producing [[IgG]] ([[IgG#Immunoglobulin G|Immunoglobulin G]]).
- **Cell-Mediated Immunity (CMI):** Elicits a very poor `cell-mediated immune response.
- **Mucosal Immunity:** Fails to induce [[B Cells#Mucosal Immunity|mucosal immunity]] (no `secretory IgA is formed).

### Administration and Dosage

- **Route:** Usually administered via the `subcutaneous route or `intramuscular route (via injections).
- **Dosage Frequency:** Because the organism cannot replicate, **multiple doses** are required initially, followed by subsequent `booster doses to maintain adequate levels of `protective immunity.
- **Need for Adjuvants:** Requires the addition of an `adjuvant to augment the `immunogenicity of the preparation.

### Advantages

- **Stability:** High stability at `room temperature, making storage and transport easier.
- **Safety Profile:** Considered highly safe; they can be administered without risk to individuals with immunodeficiency diseases and during `pregnancy.
- **No Reversion:** Zero possibility of the `vaccine strain reverting to a `virulent form.
- **No Transmission:** Does not lead to the excretion of vaccine virus, ensuring no unintended transmission to `non-immune contacts.
- **No Interference:** No interference by other `microorganisms` or `viruses in the host.

### Disadvantages

- **Duration:** Offers a shorter duration of `immunity and a lower overall effectiveness of protection compared to `live vaccines.
- **Reactogenicity:** Associated with more frequent adverse side effects (local or systemic) due to `reactogenicity, though this can be reduced through `viral purification.
- **Contraindications:** The only absolute contraindication is a severe local or general reaction to a previous dose.

---

### Examples of Killed Vaccines

**Mnemonic for Killed Viral Vaccines:** **RIP A**lways

- **R** - [[Rabies vaccine]] (`Neural vaccines and [[Non-neural vaccines]] like `purified chick-embryo cell vaccine and `human diploid cell vaccine).
- **I** - [[Influenza vaccine]] (`Killed influenza vaccine / whole virus).
- **P** - Polio vaccine (`Injectable polio vaccine / [[Childhood Immunization Programme|IPV]] / `Salk vaccine).
- **A** - [[Hepatitis A vaccine]].
- _Other Viral:_ Japanese B encephalitis vaccine (killed `Nakayama strain and Beijing strain), Kyasanur Forest Disease vaccine.

**Mnemonic for Killed Bacterial Vaccines:** **P**lease **P**rotect **T**he **C**hildren

- **P** - Plague vaccine.
- **P** - `Pertussis vaccine (whole cell).
- **T** - [[Typhoid vaccine]] (`TAB vaccine / `Epidemic typhus vaccine).
- **C** - Cholera vaccine (Killed cholera vaccine).

---

### Comparison: Killed vs. Live Vaccines

| Feature                                    | Killed Vaccine | Live Vaccine                                              |
| :----------------------------------------- | :------------- | :-------------------------------------------------------- |
| **Number of doses**                        | Multiple       | Single (Exception: [[Poliomyelitis\|Oral polio vaccine]]) |
| **Need for adjuvant**                      | Yes            | No                                                        |
| **Duration of immunity**                   | Shorter        | Longer                                                    |
| **Effectiveness of protection**            | Lower          | Greater                                                   |
| **Mimics natural infection**               | Less closely   | More closely                                              |
| **Immunoglobulins produced**               | `IgG` only     | [[IgA]] and `IgG`                                         |
| **Mucosal immunity**                       | Absent         | Induced                                                   |
| **Cell-mediated immunity**                 | Poor           | Induced                                                   |
| **Reverts back to virulent form**          | No             | Possible                                                  |
| **Excretion and transmission**             | No             | Possible                                                  |
| **Stability at room temperature**          | High           | Low                                                       |
| **Safety in immunodeficiency / pregnancy** | Safe           | Unsafe                                                    |

_Table data drawn directly from the Comparison of Killed and Live Vaccines._

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of killed vaccines vs. live vaccines, specifically highlighting the activation of humoral immunity (B-cells/IgG) by killed vaccines without significant stimulation of cytotoxic T-cells (CMI) or mucosal IgA.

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
