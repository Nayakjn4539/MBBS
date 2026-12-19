---
status: pending
tags: []
subject: Pathology
topic: Protozoal Infections
up: 305
---

# African Trypanosomiasis

### Etiology and Epidemiology

African trypanosomiasis, commonly known as sleeping sickness, is a severe systemic infection caused by kinetoplastid parasites belonging to the genus *Trypanosoma*. These protozoan parasites contain a large mass of DNA called a kinetoplast and proliferate as extracellular forms in the blood. 

The disease is classified into two distinct geographic and clinical forms based on the infecting subspecies:

| Feature | *Trypanosoma brucei rhodesiense* | *Trypanosoma brucei gambiense* |
| :--- | :--- | :--- |
| **Geographic Location** | East Africa | West Africa |
| **Clinical Course** | Acute, rapid, and virulent | Chronic and indolent |
| **Transmission Type** | Zoonotic (from wild and domestic animals) | Human-to-human |

### Transmission and Life Cycle

The infection is vector-borne, transmitted by the bite of the Tsetse fly (genus *Glossina*). 

1. **In the Vector:** After ingestion during a blood meal, the parasites multiply in the stomach of the Tsetse fly.
2. **Maturation:** They subsequently migrate to the salivary glands, where they develop into infectious, nondividing trypomastigotes.
3. **In the Host:** During the next blood meal, these trypomastigotes are inoculated into the human or animal host, where they multiply extracellularly in the bloodstream and tissues.

> [!warning] Diagram Alert
> flowchart showing the life cycle of african trypanosomiasis alternating between the tsetse fly vector and the human host

### Pathogenesis and Immune Evasion

The hallmark of African trypanosomiasis pathogenesis is the parasite's remarkable ability to evade the host's immune system through antigenic variation. 

*   **Variant Surface Glycoprotein (VSG):** The surface of the African trypanosome is entirely covered by a single, highly abundant, glycolipid-anchored protein called the VSG.
*   **Immune Response and Fever Spikes:** The host's immune system mounts a robust antibody response against the specific VSG, which, in conjunction with phagocytes, kills the majority of the circulating parasites. This massive immune clearance manifests clinically as a sharp spike of [[fever]].
*   **Antigenic Variation:** A tiny fraction of the parasite population undergoes genetic rearrangement, specifically via homologous recombination, shifting a new VSG gene into the highly active bloodstream expression site. This allows the surviving clone to express a completely new VSG on its surface.
*   **Cyclical Disease:** The new clone is invisible to the existing antibodies and begins to multiply freely until the host mounts a new antibody response. This continuous cycle of clearance and emergence of new VSG clones results in the characteristic waves of intermittent fevers.

> **Mnemonic for African Trypanosomiasis:** 
> Remember the word **TSETSE**:
> **T**rypanosoma brucei
> **S**leeping sickness
> **E**ast (*rhodesiense*) / West (*gambiense*)
> **T**setse fly vector
> **S**urface Glycoprotein (VSG) switching causes fever waves
> **E**ncephalitis (demyelinating)

### Clinical Features

The clinical presentation progresses through several stages, ultimately leading to severe neurological decline if left untreated:
*   **Intermittent fevers** (corresponding to parasitemia waves)
*   **Lymphadenopathy** and **splenomegaly**
*   **Progressive brain dysfunction** (sleeping sickness)
*   **Cachexia** (extreme wasting and lethargy)
*   **Death** (invariably fatal if untreated)

### Morphology and Histopathology

The morphological alterations in African trypanosomiasis reflect a chronic, systemic inflammatory response and direct tissue invasion. 

*   **Bite Site (Chancre):** A large, red, rubbery chancre typically forms at the site of the insect inoculation. Microscopically, it contains numerous parasites surrounded by a dense, predominantly mononuclear inflammatory infiltrate.
*   **Lymphoid Organs:** The [[lymph nodes]] and [[spleen]] become markedly enlarged due to extensive infiltration by [[lymphocytes]], plasma cells, and [[macrophages]] that are engorged with phagocytosed, dead parasites.
*   **Microvasculature:** Trypanosomes have a strong tendency to concentrate in capillary loops, notably within the choroid plexus of the brain and the glomeruli of the kidneys.
*   **Central Nervous System (CNS):** 
    *   Once the parasites breach the Blood-Brain Barrier, they induce a severe leptomeningitis.
    *   The inflammation extends deep into the brain parenchyma along the perivascular Virchow-Robin spaces.
    *   Over time, this progresses to a lethal demyelinating panencephalitis.
*   **Mott Cells:** A highly characteristic histopathological finding is the presence of Mott cells. These are altered plasma cells whose cytoplasm is distended by multiple large, spherical inclusions (globules) filled with localized [[immunoglobulins]].

> [!warning] Diagram Alert
> microscopic view of slender bloodstream trypomastigotes next to red blood cells and tissue sections showing mott cells with distinct cytoplasmic immunoglobulin globules

### Laboratory Diagnosis

Accurate and prompt diagnosis is essential for determining the appropriate pharmacological intervention.
*   **Microscopy:** The primary diagnostic method is the direct visualization of the slender, extracellular parasites in blood smears, [[lymph node]] aspirates, or fluid from the primary chancre.
*   **[[Cerebrospinal Fluid]] (CSF) Examination:** A lumbar puncture and subsequent CSF analysis are absolutely mandatory in all confirmed cases. This dictates the therapeutic approach, as the presence of parasites or significant inflammation in the CSF confirms CNS involvement, necessitating drugs capable of crossing the blood-brain barrier.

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
