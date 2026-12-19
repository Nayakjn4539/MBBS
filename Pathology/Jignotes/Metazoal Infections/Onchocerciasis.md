---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 313
---

# Onchocerciasis

### Onchocerciasis (River Blindness)

*Note: The provided sources do not contain any relevant information regarding Onchocerciasis. The following comprehensive medical notes are drawn from external medical knowledge to fulfill your request. You may want to independently verify this information.*

#### Aetiology and Transmission
*   **Causative Organism:** *[[Onchocerca volvulus]]* (a parasitic tissue nematode/roundworm).
*   **Vector:** Female *Simulium* species (black flies), which breed in fast-flowing, oxygen-rich rivers and streams.
*   **Endosymbiont:** *Wolbachia pipientis* (bacteria living intracellularly within the parasite that are essential for worm fertility and survival, and are the primary drivers of the host's inflammatory response).

#### Pathogenesis
*   **Infection:** The black fly bite introduces infective larvae into the human host's subcutaneous tissue.
*   **Maturation:** Larvae develop into adult worms (macrofilariae) over several months, aggregating in the subcutaneous tissues to form fibrous nodules called onchocercomata.
*   **Microfilariae Release:** Adult females (which can live up to 15 years) release millions of motile [[Brugia Malayi#Microfilariae|microfilariae]] that migrate primarily through the dermis, eyes, and sometimes lymphatic spaces.
*   **Inflammatory Response:** Live microfilariae cause very little inflammation and evade host immunity. The core pathology is driven by the **death of microfilariae**, which releases *Wolbachia* antigens into host tissues. This triggers an intense, immune-mediated inflammatory cascade (Type III and IV hypersensitivity reactions) leading to tissue destruction and progressive scarring.

> [!warning] Diagram Alert
> Flowchart depicting the lifecycle of Onchocerca volvulus from the Simulium vector to the human host and subsequent microfilarial tissue migration

#### Clinicopathological Features
**1. Dermatological Manifestations (Onchodermatitis)**
*   **Acute Phase:** Intensely pruritic papular rash and altered pigmentation.
*   **Chronic Phase:**
    *   **Lichenification:** Thickened, hyperkeratotic, and wrinkled skin (classically termed "lizard skin").
    *   **Depigmentation:** Patchy loss of pigment on the shins, classically termed **"leopard skin"**.
    *   **Atrophy:** Loss of dermal elasticity resulting in prematurely aged, paper-thin skin.
    *   **Hanging Groin:** Loss of elasticity in the inguinal region leading to folds of ptotic skin, often accompanied by enlarged, fibrotic lymph nodes resulting in sclerosing lymphadenitis.

**2. Subcutaneous Nodules (Onchocercomata)**
*   Present as firm, painless, mobile nodules locating over bony prominences (e.g., iliac crest, ribs, trochanters, scalp).
*   **Histopathology:** Nodules contain tangled, coiled adult *Onchocerca volvulus* worms surrounded by a dense fibrous capsule. The inflammatory infiltrate consists of macrophages, eosinophils, neutrophils, and foreign body giant cells attempting to isolate the parasites.

**3. Ocular Manifestations (River Blindness)**
*   **Anterior Segment:**
    *   **Punctate keratitis:** "Snowflake" opacities in the cornea surrounding dead microfilariae.
    *   **Sclerosing keratitis:** Progressive fibrovascular scarring leading to total corneal opacity.
    *   **Anterior Uveitis:** Chronic inflammation can lead to synechiae, pupil distortion, and secondary glaucoma.
*   **Posterior Segment:**
    *   Chorioretinitis and retinal pigment epithelial atrophy.
    *   Optic neuritis progressing to [[Optic Atrophy]] and permanent, irreversible blindness.

> [!warning] Diagram Alert
> Illustration of the human eye highlighting the anterior and posterior segment inflammatory lesions caused by migrating microfilariae

#### Laboratory Diagnosis
| Diagnostic Method | Description/Findings |
| :--- | :--- |
| **Skin Snip Biopsy** | **Gold standard.** Small, bloodless skin snips (usually from the iliac crest or calves) are placed in normal saline; emergent microfilariae are observed under a microscope. |
| **Nodule Excision/Biopsy** | Histological identification of adult *Onchocerca volvulus* worms inside the extirpated onchocercomata. |
| **Slit-lamp Examination** | Direct visualization of motile microfilariae in the anterior chamber of the eye or within the cornea. |
| **Serology / PCR** | Detection of specific antibodies (e.g., Ov16 antigen assay) or *Onchocerca volvulus* DNA in skin scratches. |
| **Mazzotti Test** | Historical/Obsolete test. Administration of a small dose of [[diethylcarbamazine]] provokes intense itching and rash if microfilariae are present (rarely used now due to the risk of severe systemic and ocular reactions). |

#### Mnemonic: **ONCHO**
*   **O**cular lesions (River blindness) / **O**nchocercomata (subcutaneous nodules)
*   **N**ematode (*Onchocerca volvulus*)
*   **C**hronic intense pruritus and structural skin changes
*   **H**anging groin / Hyper- and hypo-pigmentation ("leopard skin")
*   **O**nward transmission by the *Simulium* black fly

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
