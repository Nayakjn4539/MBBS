---
status: pending
tags: []
subject: Dermatology
topic: Epidermal Tumors
up: 254
---

# Seborrheic Keratosis

Seborrheic Keratosis (also known as basal cell papilloma) is an extremely common, benign epidermal tumor predominantly seen in aging skin. 

#### Epidemiology & Etiology
* **Age of Onset:** Typically appears in individuals over the age of 50, although some populations show a prevalence of up to 20-25% in younger individuals aged 15–25.
* **Demographics:** Most common in Caucasians, but variants frequently occur in dark-skinned individuals (African Americans and Asians).
* **Genetics:** Sporadic lesions frequently harbor activating somatic mutations in the **FGFR3**, **HRAS**, or **PIK3CA** genes.

#### Clinical Features
* **Morphology:** 
  * Early lesions begin as skin-colored, sharply demarcated brown macules.
  * Progress to oval, slightly raised, tan, light-brown, or black papules or plaques.
  * Characteristic **"stuck on" appearance**, appearing as if they could be removed with the flick of a fingernail.
  * The surface is typically greasy or warty and may display scattered keratinous plugs (giving a "currant bun" appearance).
  * The surface often becomes crumbly, resembling a loosely attached crust; removal reveals a raw, moist base.
* **Symptoms:** Usually asymptomatic, but can be associated with pruritus (itching).
* **Distribution:** 
  * Favor the face, neck, chest, back, and upper extremities. 
  * An inframammary accumulation is common.
  * *Sparing:* Characteristically, the palms, soles, and mucous membranes are entirely spared.

> [!warning] Diagram Alert
> Clinical photograph of a classic Seborrheic Keratosis on the back, showing a well-demarcated, brown, stuck-on plaque with a greasy and crumbly surface, alongside scattered keratin plugs

#### Clinical Variants
* **Dermatosis Papulosa Nigra:** A variant common in African American and Asian populations. Presents as multiple, small, blackish, dome-shaped warty papules concentrated over the central face and neck.
* **Clonal Seborrheic Keratosis:** Demonstrates intraepidermal nests that mimic an intraepidermal epithelioma of Jadassohn.

#### Histopathology
* The hallmark microscopic triad includes **hyperkeratosis**, **papillomatosis**, and **acanthosis**.
* The thickened epidermis contains pathognomonic **horn cysts**.

> [!warning] Diagram Alert
> Photomicrograph showing hyperkeratosis, acanthosis, and classical intraepidermal horn cysts typical of seborrheic keratosis

#### Associated Syndromes
* **Sign of Leser-Trélat:** The sudden and explosive eruption of numerous, pruritic seborrheic keratoses. This is an important cutaneous marker (paraneoplastic syndrome) for underlying internal malignancy, frequently associated with [[gastric adenocarcinoma]] or prostate adenocarcinoma.

#### Differential Diagnosis

| Disease | Distinguishing Features |
| :--- | :--- |
| **[[Malignant Melanoma]]** | Melanoma often has a smooth surface, asymmetric borders, and an infiltrating pattern; lacks the "stuck on" verrucous quality and horn cysts. Any solitary, atypical black SK must be biopsied to rule out melanoma. |
| **Verruca Vulgaris** | Viral warts occur primarily at trauma-prone sites (hands, knees) and can affect any age, lacking the greasy/stuck-on appearance. |
| **[[Actinic Keratosis]]** | AKs are erythematous, rough, and slightly scaly with poorly demarcated edges; typically located strictly on chronically photo-damaged skin. |
| **Pigmented Basal Cell Carcinoma** | Displays a pearly, rolled border with surface telangiectasia; lacks the superficial crumbly keratin of an SK. |

> **💡 Mnemonic: STUCK ON**
> **S**eborrheic / **S**pared palms and soles
> **T**runk, face, and upper extremities
> **U**nrelated to direct sun damage (unlike Actinic Keratosis)
> **C**rumbly, greasy surface
> **K**eratin plugs (horn cysts)
> **O**lder age group (>50)
> **N**eoplasm (benign epidermal tumor)

#### Management
* **Observation:** Lesions are benign and generally require no treatment; reassurance is appropriate.
* **Indications for Removal:** Cosmetically disfiguring, chronic irritation (e.g., catching on clothing), or if the diagnosis is in doubt (to rule out malignant melanoma).
* **Surgical Options:** 
  * **Cryotherapy** using liquid nitrogen.
  * **Curettage** (scraping off the lesion flush with the skin) with or without electrocautery, leaving minimal scarring.
  * Shave excision.
* **Important Rule:** If any lesion is atypical, changing, or surgically removed, histologic examination is mandatory to exclude malignant processes.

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
