---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 611
---

# Zoster ophthalmicus

### Definition and Etiology
*   **Zoster ophthalmicus** is a severe and localized clinical manifestation of **[[HSV Infection|Herpes zoster]]** (commonly known as shingles) that involves the eye and its surrounding facial structures.
*   It is caused by the reactivation of the latent **[[Varicella-zoster virus]]** (**VZV**), which is also classified as **Human herpesvirus 3**.
*   The virus remains dormant in the host's **sensory nerve ganglia** following a primary, childhood infection of **[[Chickenpox]]** (varicella).

### Pathogenesis
1.  **Primary Infection:** Initial exposure to the virus results in **varicella**, leading to viremia and generalized lesions.
2.  **Establishment of Latency:** The virus retreats via retrograde axonal transport and establishes lifelong latency in multiple **sensory ganglia**, most commonly the thoracic, lumbar, and the **trigeminal ganglion** (Gasserian ganglion).
3.  **Reactivation:** Triggered by a decline in cell-mediated immunity (due to advancing age, stress, or **[[immunosuppression]]**), the virus awakens and travels centrifugally down the affected **sensory nerve**.
4.  **Dermatomal Spread:** In **Zoster ophthalmicus**, the virus specifically replicates and travels along the first division (ophthalmic branch or V1) of the fifth cranial nerve (**[[trigeminal nerve]]**). 

> [!warning] Diagram Alert
> Illustration showing the anatomical distribution of the ophthalmic branch of the trigeminal nerve (V1) on the face, highlighting the strict unilateral dermatome affected by Zoster ophthalmicus across the forehead, scalp, and upper eyelid.

### Clinical Manifestations
*   **Prodromal Stage:** Patients typically experience localized **burning pain**, **hyperesthesia**, and **paraesthesias** (tingling and numbness) over the affected **dermatome** (left or right scalp, forehead, and upper eyelid) 1 to 2 days before the physical rash emerges.
*   **Rash Evolution:**
    *   Initially appears as **erythematous macules** and **papules**.
    *   Evolves quickly into clustered **vesicles** filled with clear fluid, often featuring an umbilicated (dimpled) roof.
    *   The fluid gradually becomes cloudy, transitioning into pustules.
    *   Finally, the lesions rupture and dry out, forming heavily crusted **scabs**.
*   **Key Characteristics:** The presentation consists of **unilateral painful crops** of skin rashes that strictly respect the midline of the face.

### Complications
*   **Postherpetic neuralgia** (**PHN**): The most significant and debilitating sequela of **Herpes zoster**. It is characterized by severe, chronic pain that persists for months to years after the cutaneous lesions have fully healed.
*   **Ocular Damage:** Direct viral invasion and the resulting inflammatory response can cause severe complications, including **[[conjunctivitis]]**, **[[keratitis]]**, **[[Anterior Uveitis|uveitis]]**, and potential **vision loss**.

### Laboratory Diagnosis
While the diagnosis is predominantly clinical based on the classic **dermatomal rash** preceded by pain, laboratory confirmation is utilized in atypical or severe cases:

*   **[[Tzanck smear]]**: Microscopic examination of material scraped from the base of a newly unroofed vesicle. A positive test reveals characteristic **multinucleated giant cells** (though this cannot definitively differentiate **VZV** from **[[Herpes simplex virus]]**).
*   **Direct immunofluorescence**: Uses fluorescent-tagged monoclonal antibodies for the rapid detection of **VZV antigens** in epithelial cells scraped from the lesions.
*   **[[Molecular Diagnostics|Polymerase chain reaction]]** (**[[PCR]]**): Highly sensitive and specific molecular method for detecting **viral DNA** in vesicular fluid or cerebrospinal fluid.
*   **Viral culture**: Inoculation of human fibroblast cell lines to detect a **cytopathic effect** (CPE) such as ballooning and giant cell formation. It is less commonly used due to a slow turnaround time.

### Management and Treatment
Early initiation of antiviral therapy (ideally within 72 hours of rash onset) is critical to halt the progression of the virus, accelerate healing, and minimize the severity of **postherpetic neuralgia**.

| Therapeutic Class | Specific Agents | Mechanism / Purpose |
| :--- | :--- | :--- |
| **Nucleoside analogues** | **[[Acyclovir]]**, **[[Valacyclovir]]**, **[[Famciclovir]]** | Requires initial activation by viral **thymidine kinase**. Selectively inhibits **viral DNA polymerase**, terminating **viral DNA synthesis**. |
| **[[Teratology and prescribing in pregnancy#Analgesics\|Analgesics]]** | **[[Gabapentin]]**, **Pregabalin**, NSAIDs | Directed at pain management during the acute phase and for the long-term control of **postherpetic neuralgia**. |
| **Corticosteroids** | Systemic or topical steroids | Can be used as adjunctive therapy to reduce acute local inflammation and nerve swelling. |

> **Mnemonic for VZV Antiviral Treatment:**
> **A**lways **F**ight **V**aricella!
> **A** - **Acyclovir**
> **F** - **Famciclovir**
> **V** - **Valacyclovir**

### Prevention
*   **Zoster vaccine**: Recommended for appropriate older populations (typically adults >50 years of age). Boosting the host's specific cellular immunity significantly lowers the incidence of **Herpes zoster** reactivation and drastically reduces the likelihood of developing **postherpetic neuralgia**.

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
