---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 585
---

# Cutaneous Leishmaniasis

### Etiology and Classification

`Cutaneous Leishmaniasis (CL) is a localized infection of the skin caused by obligate intracellular protozoa of the genus [[Leishmaniasis|Leishmania]]. The disease is broadly classified based on geographical distribution into Old World and New World leishmaniasis.

**Table: Comparison of Old World and New World Cutaneous Leishmaniasis**

| Feature                     | Old World Cutaneous Leishmaniasis                                                                        | New World Cutaneous Leishmaniasis                                            |
| :-------------------------- | :------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------- |
| **Causative Agents**        | Leishmania tropica complex (includes `Leishmania tropica, `Leishmania major, `Leishmania aethiopica) | Leishmania mexicana complex, Leishmania Viannia braziliensis complex |
| **Vector**                  | `Phlebotomus species (Sandfly)                                                                           | `Lutzomyia species (Sandfly)                                                 |
| **Geographic Distribution** | Asia, Africa, Middle East, Europe                                                                        | Central America, South America                                               |
| **Reservoir Hosts**         | Humans (anthroponotic), Rodents, Hyraxes (zoonotic)                                                      | Forest rodents, Dogs, Foxes, Marsupials (zoonotic)                           |

_Source data synthesized from_

_Mnemonic for Old World CL Agents:_
**T**he **M**ajor **A**ethiopian (Representing **T**ropica, **M**ajor, **A**ethiopica)

---

### Morphology

`Leishmania` exists in two morphologically distinct stages within its life cycle:

1.  **Amastigote Form:**
    - Obligate intracellular form found in [[macrophages]] and other `reticuloendothelial cells of the human host.
    - Round to oval in shape, lacks a free flagellum.
    - This is the multiplying form in humans and the infective stage to the sandfly vector.
2.  **Promastigote Form:**
    - Extracellular form found in the midgut of the `sandfly and in artificial culture media.
    - Lanceolate (pear-shaped) with a single anterior flagellum used for motility.
    - This is the infective stage to humans.

> [!warning] Diagram Alert
> Life cycle of Leishmania highlighting the injection of promastigotes by the sandfly vector, phagocytosis by human macrophages, and transformation into multiplying amastigotes

---

### Pathogenesis and Clinical Features

The disease spectrum depends heavily on the specific `Leishmania species and the host's [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] (CMI).

- **Oriental Sore (Localized Cutaneous Leishmaniasis):**
  - Caused primarily by the `Leishmania tropica complex`.
  - Commonly known by regional names such as Delhi Boil, `Aleppo Boil, or `Baghdad Button.
  - Lesions usually occur on exposed parts of the body like the face and hands.
  - The lesion begins as a painless papule, enlarges to become nodular, and eventually ulcerates with a raised margin.
  - The host has an intact CMI, resulting in a positive skin test and a low number of demonstrable parasites in the lesion.
- **Chiclero Ulcer:**
  - A specific form of New World CL caused by the `Leishmania mexicana complex`.
  - Characterized by chronic, persistent ulcerations affecting the `pinna of the ear.
  - Historically seen in forest workers harvesting chicle.
- **Diffuse Cutaneous Leishmaniasis (DCL):**
  - A rare, severe form caused by _L. amazonensis_, _L. mexicana_ (New World), and _L. aethiopica_ (Old World).
  - Characterized by a lack of a CMI response to the parasite, leading to uncontrolled parasitic replication.
  - Presents with widespread, symmetric or asymmetric non-ulcerative lesions (papules, nodules, and plaques) packed with a heavy load of `amastigotes.

---

### Laboratory Diagnosis

The diagnosis of `Cutaneous Leishmaniasis` heavily relies on demonstrating the parasite in clinical specimens.

1.  **Specimen Collection:**
    - Tissue samples, biopsies, or scrapings taken from the active, indurated edges of the skin ulcers.
2.  **Microscopy:**
    - Smears are stained with `Giemsa stain or Leishman stain.
    - Positive identification requires the visualization of `amastigotes` (often referred to as `Leishman-Donovan bodies) residing within the cytoplasm of `macrophages`.
3.  **Culture:**
    - Tissue biopsies can be inoculated into `NNN medium (Novy-MacNeal-Nicolle medium) or `Schneider's Drosophila medium.
    - Incubated at ambient temperature (22–26°C) to allow amastigotes to transform into motile `promastigotes, which can be detected under the microscope.
4.  **Immunological and Skin Tests:**
    - **Montenegro test** (also known as the Leishmanin test): An intradermal skin test that detects delayed hypersensitivity (CMI) to Leishmania antigens.
    - The test is generally _positive_ in localized CL (indicating prior exposure and robust CMI) but remains _negative_ in active Diffuse Cutaneous Leishmaniasis.
    - Antibody detection is often poorly sensitive and of limited use for pure cutaneous disease.

---

### Treatment

Management depends on the geographic origin of the infection (Old vs. New World) and the severity of the lesions.

- **Pentavalent antimonials**: The traditional drugs of choice for leishmaniasis.
  - Preparations include [[Sodium stibogluconate]] and `Meglumine antimoniate.
  - For localized Old World CL, 1–3 ml of antimonial preparations can be directly infiltrated at the base of the lesions, repeated 2-3 times at 1-2 day intervals.
- **Systemic Therapy:**
  - Systemic treatment is highly recommended for New World CL because the lesions tend to be more chronic, multiple, and carry a higher risk of progressing to mucosal involvement ([[Leishmaniasis#Mucocutaneous Leishmaniasis|Mucocutaneous leishmaniasis]] or Espundia).
- **Alternative/Refractory Treatments:**
  - For relapse or resistant cases, systemic agents such as [[Amphotericin|Liposomal amphotericin B]] or oral [[Miltefosine]] are utilized.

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
