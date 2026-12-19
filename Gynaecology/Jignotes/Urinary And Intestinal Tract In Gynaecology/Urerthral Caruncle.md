---
status: pending
tags: []
subject: Gynaecology
topic: Urinary And Intestinal Tract In Gynaecology
up: 252
---

# Urerthral Caruncle

# Urethral Caruncle

### Definition
A [[Urerthral Caruncle#Urethral Caruncle|urethral caruncle]] is a benign, red, fleshy, and polypoid lesion found at the **external urethral meatus**. It is the most common benign tumor of the female urethra. It typically arises from the posterior lip of the urethral meatus.

### Etiology and Pathogenesis
The exact cause is idiopathic, but it is strongly associated with **estrogen deficiency**.
*   **Hypoestrogenism:** Commonly seen in [[Chronic Cystitis#Postmenopausal Women|postmenopausal women]]. The lack of estrogen leads to atrophy of the urethral lining.
*   **Chronic Irritation:** Chronic inflammation or irritation of the urethral mucosa contributes to the formation of granulation tissue.
*   **Ectropion:** It represents a localized form of urethral prolapse (ectropion of the urethral mucosa) which subsequently becomes secondarily infected, ulcerated, and granulomatous.

### Pathology
Histologically, the caruncle consists of:
*   Loose connective tissue stroma.
*   High vascularity (dilated blood vessels).
*   Infiltration by inflammatory cells (lymphocytes and plasma cells).
*   Covering of either transitional epithelium or squamous epithelium, which may be ulcerated or hyperplastic.

> [!warning] Diagram Alert
> Illustration of the female perineum showing the external urethral meatus with a small, red, sessile mass located on the posterior lip, depicting a urethral caruncle

### Clinical Features
Many caruncles are asymptomatic and discovered incidentally during a pelvic examination. When symptomatic, they present with:

**Symptoms**
*   **Vaginal Bleeding:** Often presents as blood spotting on undergarments or toilet paper (a common cause of postmenopausal bleeding unrelated to the uterus).
*   **Pain:** The lesion can be exquisitely tender to touch.
*   **Urinary Symptoms:** Dysuria (painful urination), urinary frequency, and urgency.
*   **Dyspareunia:** Pain during sexual intercourse due to direct contact with the tender lesion.

**Signs (On Examination)**
*   **Appearance:** A small, bright red, sessile or pedunculated mass resembling a raspberry.
*   **Location:** Almost exclusively found on the **posterior lip** of the external urethral meatus.
*   **Palpation:** Soft in consistency but may be very tender. It often bleeds easily on manipulation.

### Differential Diagnosis
It is crucial to differentiate a benign caruncle from malignant conditions.

| Condition | Distinguishing Features |
| :--- | :--- |
| **Urethral Caruncle** | Focal lesion (usually posterior lip), soft, tender, bleeds on touch. |
| **Urethral Prolapse** | Circumferential (donut-shaped) protrusion of mucosa; often seen in prepubertal girls or postmenopausal women; usually not tender unless thrombosed. |
| **Urethral Carcinoma** | Hard/indurated consistency, irregular borders, excessive bleeding, inguinal lymphadenopathy. *Biopsy is mandatory if induration is present.* |
| **Urethral Diverticulum** | Mass felt along the anterior vaginal wall; may express pus/urine on compression; confirmed by MRI or cystourethroscopy. |
| **Skene's Gland Cyst** | Lateral location relative to the meatus. |
| **[[Condyloma Acuminata]]** | Warty appearance, often multiple lesions elsewhere on vulva/vagina. |

### Diagnostic Evaluation
1.  **Clinical Examination:** Diagnosis is primarily visual based on the characteristic appearance and location.
2.  **Cystourethroscopy:** Generally not required unless there is suspicion of the lesion extending high into the urethra or bladder neck.
3.  **Biopsy/Excision:** Essential if:
    *   The lesion is indurated (hard).
    *   The appearance is atypical.
    *   The lesion does not respond to conservative therapy.
    *   This is the definitive way to rule out urethral carcinoma, [[melanoma]], or [[lymphoma]].

### Management
Treatment depends on the severity of symptoms.

#### 1. Conservative Management
For asymptomatic or mildly symptomatic small lesions:
*   **Topical Estrogen Cream:** Application of estrogen cream (e.g., Premarin) to the urethra and vagina helps reverse atrophy, reduce inflammation, and may shrink the lesion.
*   **Warm Sitz Baths:** To soothe local inflammation.
*   **Anti-inflammatory agents:** Topical steroids may occasionally be used.

#### 2. Surgical Management
Indicated for large, symptomatic, bleeding lesions, or when the diagnosis is uncertain (to exclude malignancy).
*   **Excision:** Complete surgical removal of the caruncle.
*   **Ablation Techniques:**
    *   **[[Cryosurgery]]:** Freezing the lesion (less scarring but lacks histology specimen).
    *   **Laser Vaporization:** Using CO2 laser.
    *   **Electrocautery:** Cauterization of the base after excision to ensure hemostasis.
*   **Ligation:** For pedunculated lesions, the base can be ligated.

*Note: Care must be taken during surgery to avoid damaging the urethral sphincter, which could lead to incontinence, or causing scarring that leads to urethral stenosis.*

### Prognosis and Complications
*   **Recurrence:** Can occur, but is less likely if the underlying hypoestrogenism is treated.
*   **Stenosis:** Post-surgical scarring may lead to meatal stenosis (rare).
*   **Malignancy:** While caruncles are benign, they can coexist with or mimic carcinoma; hence, the threshold for biopsy should be low in atypical cases.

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
