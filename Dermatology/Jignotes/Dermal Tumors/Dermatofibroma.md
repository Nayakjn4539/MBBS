---
status: pending
tags: []
subject: Dermatology
topic: Dermal Tumors
up: 264
---

# Dermatofibroma

**Dermatofibroma** (also known as **fibrous histiocytoma** or **sclerosing hemangioma**) is a very common, benign fibrohistiocytic tumor of the skin. It represents a localized proliferation of **[[Scleroderma|fibroblasts]]** and **myofibroblasts** of primitive mesenchymal origin, specifically derived from **Factor XIIIa-positive dermal dendrocytes**. 

The exact etiology is debated; it may be a true neoplasm or a reactive tissue process initiated by minor trauma, such as an **insect bite** or a blunt injury. 

---

### **Clinical Features**

* **Age of Onset:** Most frequently encountered in middle-aged adults. It is seldom seen in children.
* **Morphology:** 
  * Presents as a single, round, or ovoid **papule** or **nodule**.
  * Size generally ranges from 4 to 20 mm, although giant lesions (> 5 cm) can occasionally occur.
  * Color is highly variable: reddish-brown, tan, pink, or sometimes with a yellowish hue.
  * The nodule is firm, hard, and sharply circumscribed, feeling like a small button embedded tightly within the skin. 
  * It is adherent to the overlying epidermis, which may be slightly thinned or depressed.
* **Dimple Sign (Fitzpatrick's sign):** This is a highly characteristic and pathognomonic clinical maneuver. When the lesion is grasped gently and squeezed laterally between the thumb and forefinger, it produces a dell-like depression (dimpling) over the nodule.
* **Distribution:** Principal locations are the lower extremities, the arms (above the elbows), and the sides of the trunk.
* **Course:** The lesions typically grow slowly to a certain size, cease growing, and remain stationary indefinitely as harmless lumps.

> [!warning] Diagram Alert
> Illustration showing the lateral pinching of a dermatofibroma to demonstrate the positive "dimple sign"

---

### **Multiple Dermatofibromas**

While dermatofibromas are typically solitary or few in number, the sudden eruptive appearance of multiple dermatofibromas (often dozens) can serve as a cutaneous marker for an underlying altered immune state. 
**Key Associations Include:**
* **[[Systemic lupus erythematosus]]** (SLE)
* Chronic use of **prednisone** or other **immunosuppressive drugs**
* **[[Chronic Myeloid Leukemia|Chronic myelogenous leukemia]]**
* **[[HIV  AIDS|HIV infection]]**

---

### **Histopathology**

A skin biopsy reveals distinctive features involving both the epidermis and the dermis:

* **Epidermal Changes:** Overlying **acanthosis** (epidermal thickening) is a classic feature. There is often induction of primitive epithelial germs or mature follicular structures. **[[Basal cell carcinoma]]**-like changes can sometimes be seen overlying the tumor.
* **Dermal Changes:** 
  * A poorly circumscribed dermal mass composed of close whorls and interlacing fascicles of fibrous tissue, containing numerous spindle cells and histiocytic cells.
  * **Collagen trapping:** At the periphery of the lesion, the tumor cells characteristically extend between and surround individual pre-existing, thickened collagen bundles.
  * The cells may have vacuolated or granular cytoplasm. 
  * **Hemosiderin** deposition, **foam cells**, and lipid deposits are frequently present.
  * **Touton giant cells** containing hemosiderin are highly characteristic and virtually pathognomonic when present.
  * Occasionally, large, striking atypical histiocytic cells ("monster cells") may be seen, but mitotic figures are rare.

#### **Immunohistochemistry Profile**

Immunostaining is crucial to differentiate dermatofibroma from other spindle cell tumors.

| Marker | Status in Dermatofibroma |
| :--- | :--- |
| **Factor XIIIa** | **Positive** (diffuse) |
| **CD10** | **Positive** |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | **Positive** |
| **CD34** | **Negative** |
| **[[Tumour Markers\|S-100]]** | **Negative** |
| **MAC387** | **Negative** |

*Mnemonic to distinguish DF from its malignant mimic DFSP:* 
**DF** is **F**actor XIIIa positive but CD34 negative. 
**DFSP** is **CD34** positive but Factor XIIIa negative.

---

### **Variants of Dermatofibroma**

* **Sclerosing Hemangioma:** Pronounced vascular components simulating a hemangioma.
* **Epithelioid Cell Histiocytoma:** Appears as dome-shaped papules composed of bland epithelioid cells; also positive for Factor XIIIa.
* **Deep Penetrating Dermatofibroma:** Grows into the subcutaneous tissue through fibrous septa or with a pushing front, but lacks the extensive lacy/lamellar infiltrative growth pattern of DFSP.
* **Pigmented Dermatofibroma:** Can clinically and histologically mimic a **Bednar tumor** (pigmented DFSP) or melanoma but stains negative for CD34 and S-100.

---

### **Differential Diagnosis**

* **[[Dermatofibrosarcoma protuberans]] (DFSP):** A malignant spindle cell tumor. Clinically presents as an asymmetric, protuberant plaque. Histologically, it deeply infiltrates the subcutaneous fat in a honeycomb/lacy pattern, lacks the overlying epidermal acanthosis, and is **CD34 positive** / Factor XIIIa negative.
* **[[Malignant Melanoma|Nodular melanoma]]:** Lacks the dimple sign; histologically shows atypical melanocytes and is positive for S-100, Melan-A, and HMB-45.
* **[[Spitz nevus]]:** Commonly seen in children; presents as a pink-red papule.
* **[[Keloid]] / [[Hypertrophic scar]]:** History of significant trauma; lacks the dimple sign and is composed of thick, eosinophilic collagen bundles.
* **Prurigo nodularis:** Intensely pruritic nodules with marked excoriation and pseudoepitheliomatous hyperplasia.

---

### **Treatment**

* **Observation (Treatment of Choice):** Because dermatofibromas are completely benign, asymptomatic lesions are best left alone with patient reassurance.
* **Surgical Excision:** Indicated if the lesion is symptomatic (e.g., painful or itchy), gets repeatedly traumatized (e.g., while shaving the legs), is cosmetically bothersome to the patient, or if there is any diagnostic uncertainty regarding malignancy. 
* *Note:* Simple superficial shave excisions are usually inadequate as the tumor extends deep into the dermis, often leading to recurrence. A full-thickness excision is required for complete removal.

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
