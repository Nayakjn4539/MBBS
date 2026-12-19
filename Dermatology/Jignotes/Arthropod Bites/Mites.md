---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 104
---


# Mites and Mite Infestations (Acariasis)

Mites belong to the class Arachnida and the order Acarina. Unlike insects, adult and nymph stages of arachnids possess eight legs, while larval forms possess six legs. They are responsible for a variety of intensely pruritic cutaneous dermatoses and act as vectors for significant systemic infections.

## 1. Scabies 
[[Scabies]] is a highly contagious, intensely pruritic skin infestation caused by the Sarcoptes scabiei var. hominis mite. 

### Pathogenesis and Clinical Features
*   **Transmission:** Direct skin-to-skin contact or through contaminated fomites (clothing/bedding).
*   **Symptoms:** Asymptomatic for the first 4 weeks in primary infestation. Presents with severe, intractable nocturnal pruritus (itching worse at night) due to delayed hypersensitivity to the mite, its ova (eggs), and scybala (feces). Close contacts often have a similar itchy eruption.
*   **Primary Lesion:** The burrow is pathognomonic. It appears as a wavy, grayish-white, thread-like tunnel within the stratum corneum lodging the adult female mite.
*   **Distribution Pattern:** Typically follows the Circle of Hebra.

> **Mnemonic for Scabies Distribution: WAIST**
> **W**eb spaces of fingers and toes
> **A**xillae and Areolae
> **I**nner wrists and flexor aspects of arms
> **S**crotum and shaft of penis
> **T**ummy (Umbilicus) and Trunk
> *(Note: The face and scalp are characteristically spared in adults but can be involved in infants).*

### Clinical Variants
*   **Infantile Scabies:** Face, palms, and soles are characteristically involved (due to underdeveloped [[sebaceous glands]]). Presents often with vesicular lesions on the palms and soles.
*   **Nodular Scabies:** A hypersensitivity response to the dead mite. Presents as severely pruritic, dull-red/brown nodules (3–5 mm) that persist for months, typically on the scrotum, penis, [[vulva]], and axillae. 
*   **Crusted Scabies (Norwegian Scabies):** The most severe variant, seen in immunosuppressed individuals (e.g., [[Human Immunodeficiency Virus]], lepromatous leprosy, patients with [[Down syndrome]] or neurological deficits). 
    *   *Pathogenesis:* Poor immune response allows unchecked mite proliferation (up to millions of mites). Pruritus is paradoxically minimal or absent.
    *   *Morphology:* Widespread hyperkeratotic, crusted, psoriasis-like plaques with marked fissuring. Highly contagious.

> [!warning] Diagram Alert
> Microscopic view of Sarcoptes scabiei mite, ova, and scybala (feces) from a skin scraping mounted in mineral oil

### Diagnosis and Treatment
*   **Diagnosis:** Clinical identification of burrows. Confirmed by microscopic demonstration of the mite, ova, or scybala from a skin scraping mounted in [[KOH Mount|potassium hydroxide]] (KOH) or mineral oil. 
*   **Treatment:**
    1.  **Permethrin 5% cream:** Drug of choice. Applied from the neck down to cover the entire body. Left overnight (8–14 hours) and washed off. Must be repeated after 1 week to kill newly hatched nymphs.
    2.  **Oral Ivermectin:** Prescribed at a dose of 200 mcg/kg. (Avoid in pregnancy and children < 15 kg).
    3.  **Supportive:** Antihistamines for pruritus. Topical steroids or intralesional steroids for nodular scabies.
    4.  **Environmental:** Wash clothing and bedding in hot water. Treat all family members and close contacts simultaneously.
    5.  *Crusted Scabies specific Rx:* Requires a combination of oral ivermectin, topical permethrin, and [[keratolytics]] (e.g., salicylic acid) to penetrate the thick crusts.

---

## 2. Trombiculid Mites (Chiggers / Harvest Mites)
Larval forms of trombiculid mites (commonly called chiggers) attach to the skin, typically around areas of tight clothing (e.g., belt lines, socks), causing intensely pruritic papules.

*   **Disease Transmission:** They are the vector for [[Scrub Typhus]] (caused by the bacterium [[Orientia tsutsugamushi]]).
*   **Clinical Presentation of Scrub Typhus:** Acute febrile illness, CNS symptoms, and the presence of an eschar (a painless black necrotic scab surrounded by an erythematous halo) at the site of the bite.
*   **Treatment:** [[Doxycycline]].

> [!warning] Diagram Alert
> Trombiculid mite bite showing a central black eschar with surrounding erythema typical of Scrub Typhus

---

## 3. Demodex Mites
Demodex folliculorum and Demodex brevis are normal commensal mites of human hair follicles and sebaceous glands.
*   **Pathogenic Associations:** Overproliferation is strongly implicated in the pathogenesis of [[Rosacea]] and Eosinophilic Folliculitis (a severely pruritic eruption commonly seen in Human Immunodeficiency Virus patients).
*   **Treatment:** Topical [[Permethrin]], [[Ivermectin]], or [[Metronidazole]].

---

## 4. Other Environmental and Animal Mites
A variety of mites that typically infest animals or agricultural products can cause transient, highly pruritic papulovesicular eruptions in humans. 

| Mite Species | Common Name / Source | Clinical Condition / Disease Transmitted |
| :--- | :--- | :--- |
| **Cheyletiella blakei** | Nonburrowing cat/dog/rabbit mite | Causes severe pruritus; visible on pets as "walking dandruff". |
| **Ornithonyssus bacoti** | Tropical rat mite | Causes Rat mite itch; Transmits [[endemic typhus]]. |
| **Liponyssoides sanguineus** | House mouse mite | Vector for [[Rickettsialpox]] (caused by Rickettsia akari). |
| **Dermatophagoides pteronyssinus** & **Dermatophagoides farinae** | House dust mites | Major allergens implicated in triggering [[Atopic Dermatitis]] and allergic asthma. |
| **Acarus siro** | Vanilla pod mite | Causes Vanillism (dermatitis in vanilla workers). |
| **Tyrophagus longior** | Copra mite | Causes Copra itch. |
| **Pyemotes ventricosus** | Straw itch mite | Causes Grain itch in agricultural workers. |

> **Mnemonic for Rodent Mite Transmissions:**
> **M**ice transmit **P**ox *(House **M**ouse mite -> Rickettsial**P**ox)*
> **R**ats transmit **T**yphus *(Tropical **R**at mite -> Endemic **T**yphus)*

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
