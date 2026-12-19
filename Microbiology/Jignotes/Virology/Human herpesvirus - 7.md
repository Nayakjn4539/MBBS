---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 199
---

# Human herpesvirus - 7

### Human Herpesvirus 7 (HHV-7)

#### Classification and Taxonomy
| Taxonomic Level | Classification |
| :--- | :--- |
| **Family** | [[Herpesviridae]] |
| **Subfamily** | Betaherpesvirinae (Cytomegalovirus group) |
| **Genus** | Roseolovirus |
| **Nucleic Acid** | Linear, double-stranded DNA (dsDNA) |

#### Virology and Characteristics
* **Discovery:** Human herpesvirus 7 was first isolated in 1990 from the [[Cell Mediated Immunity|CD4 T cells]] of healthy individuals.
* **Genetic Similarity:** It exhibits a 30–50% DNA homology (genomic sequence similarity) with Human herpesvirus 6 (HHV-6). Both of these viruses are grouped under the same genus.
* **Target Cells:** The virus primarily infects and exhibits tropism for [[lymphocytes]], particularly CD4 T cells.
* **Viral Structure:** Like other herpesviruses, HHV-7 possesses an icosahedral capsid surrounded by an amorphous proteinaceous tegument and an outer lipid envelope studded with glycoprotein spikes.
* **Latency:** It possesses the hallmark property of all herpesviruses: the ability to establish a latent infection in the host after primary exposure, with the potential for periodic reactivation.

> [!warning] Diagram Alert
> Schematic diagram showing the structure of Human herpesvirus 7 including the dsDNA, icosahedral capsid, tegument, and lipid envelope with glycoprotein spikes

#### Clinical Manifestations
While primary infections can often be asymptomatic, HHV-7 is clinically associated with several conditions:
* **Dermatological:** Strongly associated with the development of **[[pityriasis rosea]]**, an acute, self-limiting papulosquamous skin eruption.
* **Neurological:** Capable of crossing into the central nervous system, leading to **febrile seizures** (often accompanying high fever in young children) and viral **[[Rabies|encephalitis]]**.
* **Systemic Symptoms:** Commonly presents with high **[[fever]]**, and can also manifest with non-specific **respiratory signs** or **gastrointestinal signs**.

#### Laboratory Diagnosis
* **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** The most definitive and highly sensitive method for diagnosing active HHV-7 infection. It detects specific viral DNA sequences in clinical samples such as blood or [[cerebrospinal fluid]] (in cases of suspected encephalitis).
* Routine viral isolation and culture are generally difficult and not commonly performed for HHV-7 in standard clinical settings.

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
