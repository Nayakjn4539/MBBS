---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 523
---

# Fasciolopsiasis

### Etiology and Overview

**Fasciolopsiasis** is an intestinal infection caused by [[Fasciolopsis buski]], commonly known as the giant intestinal fluke. It is the largest and most common intestinal trematode (fluke) that infects humans.

### Epidemiology and Habitat

- **Geographical Distribution:** The disease is primarily endemic in `Southeast Asian countries including India, China, Pakistan, Bangladesh, Thailand, and Malaysia.
- **Habitat:** The adult worms reside attached to the mucosa of the [[Parts of GI System|duodenum]] and `jejunum of humans and pigs.

### Morphology

**1. Adult Worm**

- Appears large and fleshy, typically measuring 2–7.5 cm in length.
- Unlike liver flukes, it lacks a cephalic cone.
- The `oral sucker and `ventral sucker lie close to each other.
- The intestinal caeca do not have lateral branches.

**2. Eggs**

- They are large (130–140 µm × 80–85 µm), `operculated eggs.
- They are bile stained (appearing yellowish-brown).
- _Diagnostic challenge:_ The eggs of _F. buski_ are morphologically indistinguishable from those of [[Fasciola hepatica]], `Echinostoma, and `Gastrodiscoides.

#### Table: Differences between Adult Worms of F. hepatica and F. buski

| Properties                  | _Fasciola hepatica_   | _Fasciolopsis buski_         |
| :-------------------------- | :-------------------- | :--------------------------- |
| **Size**                    | Smaller (up to 3 cm)  | Bigger (2–7.5 cm)            |
| **Anterior end (shoulder)** | Bears a cephalic cone | Doesn't have a cephalic cone |
| **Suckers**                 | Well separated        | Lie close to each other      |
| **Intestinal caeca**        | Bear lateral branches | Don't have lateral branches  |

### Life Cycle

Trematodes generally complete their life cycle in three different hosts.

- **Definitive Hosts:** Humans and Pigs.
- **First Intermediate Host:** `Fresh water snail.
- **Second Intermediate Host:** `Aquatic plant.
- **Infective Form:** `Metacercariae encysted on aquatic plants.
- **Mode of Transmission:** Humans acquire the infection by ingesting raw or undercooked aquatic plants harboring the infective `metacercariae`.

> [!warning] Diagram Alert
> Life cycle of Fasciolopsis buski showing transmission from definitive hosts (humans/pigs) excreting eggs, to snails, to encystation on aquatic plants as metacercariae, and final ingestion by humans

### Laboratory Diagnosis

**1. Stool Microscopy**

- **Direct wet mount:** Used to detect the characteristic large `operculated eggs`.
- **Concentration techniques:** If the worm burden is low, [[stool concentration techniques]] using `sedimentation methods are highly recommended to increase diagnostic sensitivity.

**2. Adult Worm Identification**

- Because the eggs of _F. buski_ are identical to several other flukes, a definitive species identification can only be made following the recovery and morphological identification of the `adult worm passed in the stool.

### Treatment

- **Drug of Choice:** [[Praziquantel]] is highly effective. The recommended dosage for adults is 25 mg/kg, given in three divided doses in 1 day.
- **Alternative Therapy:** [[Niclosamide]] can be used as an alternative treatment.

### Mnemonic

To easily remember the key features of the causative agent, remember **B U S K I**:

- **B** - **B**ile-stained, large operculated eggs
- **U** - **U**pper GI habitat (`duodenum` and `jejunum`)
- **S** - **S**nail (first intermediate host)
- **K** - **K**illed by `Praziquantel` (Drug of choice)
- **I** - **I**ntestinal fluke (Giant)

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
