---
status: pending
tags: []
subject: Dermatology
topic: Medical Therapies
up: 327
---

# Phototherapy

Phototherapy is a cornerstone modality in dermatology that utilizes specific wavelengths of ultraviolet radiation to treat various inflammatory, neoplastic, and pigmentary skin disorders. 

> [!warning] Diagram Alert
> Flowchart illustrating the electromagnetic spectrum of UV light, breaking down into UVA (320-400 nm), UVB (290-320 nm), and UVC (200-290 nm), alongside a cross-section of the skin showing the depth of penetration for each wavelength (e.g., UVB penetrating the epidermis, UVA penetrating into the dermis).

#### Mechanisms of Action
The therapeutic effects of phototherapy are achieved through several key mechanisms:
* **Immunomodulation**: UV light upregulates anti-inflammatory [[Cytokines|cytokines]] (such as [[Interleukins|interleukin-10]]) and downregulates pro-inflammatory markers.
* **Apoptosis**: It induces programmed cell death of pathogenic [[T lymphocytes]] and other inflammatory cells in the [[epidermis]] and dermis.
* **Alteration of Keratinocyte Proliferation**: It helps normalize cell turnover, which is particularly useful in hyperproliferative disorders like [[psoriasis]].
* **Stimulation of Melanocytes**: It promotes migration and melanin production in melanocytes, utilized in pigmentary disorders.

#### Modalities of Phototherapy

| **Modality** | **Wavelength** | **Key Characteristics** |
| :--- | :--- | :--- |
| **Narrow-band UVB (NB-UVB)** | 311–312 nm | The most commonly used phototherapy. Highly effective with a lower risk of burning compared to Broad-band UVB. |
| **Broad-band UVB (BB-UVB)** | 290–320 nm | Older modality, largely replaced by NB-UVB due to higher erythema risk. |
| **[[Psoriasis\|PUVA therapy]]** | 320–400 nm | Combines a photosensitizer (psoralen, given topically or orally) with UVA radiation. Achieves deeper penetration into the reticular dermis. |
| **UVA1 phototherapy** | 340–400 nm | Penetrates deepest into the dermis. Often utilized for sclerosing and deep inflammatory conditions. |
| **Excimer laser / Targeted UVB** | 308 nm | Delivers high-dose monochromatic UVB directly to localized lesions, sparing normal skin. |

#### Major Clinical Indications

**1. Psoriasis**
Phototherapy is a first-line treatment for moderate-to-severe psoriasis vulgaris. It suppresses rapid epidermal turnover and clears plaques.
* **Special Regimens in Psoriasis:**
  * **Goeckerman regimen**: Combination of topical coal tar + NB-UVB.
  * **Ingram's regimen**: Combination of topical coal tar + NB-UVB + dithranol (also known as anthralin).

**2. [[Vitiligo]]**
* NB-UVB is the treatment of choice for generalized vitiligo because it stimulates functioning melanocytes to migrate from the hair follicle reservoir to the depigmented epidermis.
* **Excimer laser** (308 nm) is highly effective for localized vitiligo.

**3. [[Atopic Dermatitis]]**
* Useful for chronic, recalcitrant atopic dermatitis that fails topical therapy. NB-UVB or PUVA therapy reduces pruritus and clears lichenified plaques.

**4. Cutaneous T-Cell Lymphoma ([[Mycosis Fungoides]])**
* **Patch stage mycosis fungoides**: Responds excellently to NB-UVB.
* **Plaque stage mycosis fungoides**: Thicker lesions require deeper penetration; therefore, PUVA therapy is the modality of choice. 

**5. Other Dermatoses**
* **[[Pityriasis rosea]]**: UVB can accelerate the resolution of the eruption and relieve pruritus.
* **[[Lichen planus]]**: Widespread cases respond to NB-UVB or PUVA therapy.
* **Pityriasis lichenoides**: Both acute (PLEVA) and chronic forms respond well to NB-UVB.
* **[[Granuloma annulare]]**: Disseminated forms can be treated with PUVA therapy or UVA1 phototherapy.
* **Sclerosing conditions**: [[Localized Scleroderma|Morphea]] and localized scleroderma often show improvement with deep-penetrating UVA1 phototherapy.

#### Photodynamic Therapy (PDT)
A related light-based therapy that utilizes a topical photosensitizing agent (such as **5-aminolevulinic acid** or **methyl aminolevulinate**) followed by exposure to a specific visible light source (usually blue or red light).
* **Key Indications**: [[Actinic keratosis]], superficial basal cell carcinoma, and Bowen's disease. 

#### Adverse Effects and Contraindications

**Acute Side Effects:**
* Erythema (sunburn-like reaction)
* Pruritus and dry skin (xerosis)
* Blistering
* Nausea or GI upset (specifically related to oral psoralen ingestion in PUVA).

**Chronic Side Effects:**
* **Photoaging**: Wrinkling, lentigines, and loss of skin elasticity.
* **Carcinogenesis**: Increased risk of non-melanoma skin cancer, particularly [[squamous cell carcinoma]] (SCC), which is strongly correlated with high cumulative doses of PUVA therapy. NB-UVB has a significantly lower carcinogenic risk profile compared to PUVA.

> **Mnemonic for Key Phototherapy Indications:** 
> **P**lease **V**iew **M**y **A**wesome **L**ight!
> **P** - Psoriasis / Pityriasis rosea
> **V** - Vitiligo
> **M** - Mycosis fungoides
> **A** - Atopic dermatitis
> **L** - Lichen planus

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
