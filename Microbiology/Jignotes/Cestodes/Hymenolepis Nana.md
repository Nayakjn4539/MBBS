---
status: pending
tags: []
subject: Microbiology
topic: Cestodes
up: 293
---


# Hymenolepis nana (Dwarf Tapeworm)

## General Characteristics
- It is the smallest cestode (tapeworm) infecting humans, earning it the common name **dwarf tapeworm**.
- The name *Hymenolepis* refers to a thin membrane covering the eggs (*Hymen* = membrane, *lepis* = covering), and *nana* indicates its small size.

## Morphology

### Adult Worm
- **Size**: Measures 1–4 cm in length.
- **Scolex**: The head region is armed with four suckers and a retractile rostellum containing a single row of hooklets.
- **Proglottids**: The body consists of approximately 200 segments. The mature proglottids are characteristically broader than they are long.

### Egg
- **Shape and Size**: Spherical to oval in shape, measuring 30–47 µm.
- **Membranes**: Possesses two membranes—an outer egg shell and an inner embryophore. The space between these two membranes is filled with yolk granules.
- **Contents**: Encloses an oncosphere equipped with six hooklets.
- **Polar Filaments**: Both poles of the embryophore are thickened, from which 4 to 8 polar filaments emerge.
- **Staining Properties**: It is **non-bile stained** (colorless in a saline mount). It holds the distinction of being the only cestode egg that does not take up [[bile]] stain when passed through the intestinal tract.

### Larva
- The larval form is known as a cysticercoid.
- Structurally, it is solid except for the proximal portion, which is vesicular and contains the invaginated scolex.

> [!warning] Diagram Alert
> Schematic diagram illustrating the morphological features of Hymenolepis nana adult worm, cysticercoid larva, and the characteristic egg with polar filaments

## Life Cycle
Hymenolepis nana is unique among cestodes as it can complete its life cycle with or without an intermediate host, presenting two distinct cycles:

### Direct Cycle (Most Common)
- **Host**: Man acts as the only host (no intermediate host is required). Rodents (such as rats and mice) can also serve as definitive hosts.
- **Infective Form**: Embryonated eggs.
- **Mode of Transmission**: 
  - Ingestion of food or water contaminated with feces containing the eggs.
  - **Autoinfection**: Eggs released in the small intestine can hatch internally without leaving the host, leading to a massive increase in worm burden.
- **Development**: Once ingested, eggs hatch in the small intestine. The released oncospheres penetrate the intestinal wall and develop into cysticercoid larvae within 4–5 days. These larvae later emerge into the intestinal lumen, attach to the mucosa, and mature into adult worms.

### Indirect Cycle
- **Definitive Host**: Man or rodents.
- **Intermediate Host**: Insects, such as [[fleas]] or beetles.
- **Mode of Transmission**: Humans (often children) acquire the infection by accidental ingestion of an infected insect harboring the cysticercoid larva.

## Clinical Features and Pathogenicity
- **Asymptomatic**: The vast majority of infections cause no symptoms.
- **Symptomatic Infection**: Usually occurs when the infection is heavy (worm burden exceeding 1000–2000 worms), often driven by internal autoinfection. 
- **Symptoms Include**:
  - Anorexia (loss of appetite)
  - Abdominal pain
  - Headache
  - Dizziness
  - [[Acute Diarrhoeal Diseases|Diarrhea]]

## Laboratory Diagnosis

| Diagnostic Modality | Findings |
| :--- | :--- |
| **Stool Examination** | Direct microscopy or concentration techniques detect the characteristic **non-bile stained eggs** with polar filaments located between the shell membranes. |
| **Blood Investigation** | Demonstrates [[Pulmonary Eosinophilia\|eosinophilia]] (levels of 5% or more). |

## Treatment

- **Drug of Choice**: [[Praziquantel]] (25 mg/kg as a single dose). It is highly effective because it eradicates both the adult worms residing in the intestinal lumen and the cysticercoid larvae embedded in the intestinal villi.
- **Alternative Therapy**: [[Nitazoxanide]] (500 mg twice daily for 3 days) can be used as an alternative agent.

## Prevention and Control
- Maintenance of good personal hygiene and improved sanitation to prevent fecal-oral transmission.
- In endemic settings or during epidemics, mass chemotherapy coupled with hygiene education is effective in eradicating the disease.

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
