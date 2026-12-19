---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 721
---

# Scrotum

The scrotum is a cutaneous, fibromuscular sac located located posteroinferior to the penis and anterior to the perineum. It is uniquely adapted to house, protect, and maintain the temperature of the male gonads and their associated ducts. 

#### Contents
The scrotum contains the following bilateral structures:
*   Right and left [[Testis]]
*   Right and left [[Epididymis]]
*   Lower parts of the right and left [[Spermatic cord]]

#### External Features and Characteristics
*   **Skin:** The scrotal skin is thin, highly elastic, deeply pigmented, and contains hair follicles. It is uniquely devoid of fat but is very rich in sebaceous and sweat glands.
*   **Median Raphe:** Externally, the scrotum is divided into right and left halves by a cutaneous ridge called the median raphe. This line extends anteriorly to the ventral surface of the penis and posteriorly to the anus, representing the embryological line of fusion of the labioscrotal swellings.
*   **Asymmetry:** The left half of the scrotum typically hangs slightly lower than the right. This occurs because the left spermatic cord is longer than the right.
*   **Thermoregulation:** Proper spermatogenesis requires a temperature 2–3°C lower than core body temperature. The scrotum achieves this via its exposed position, lack of insulating fat, rich vascular network, and the action of the **Dartos muscle**. 

> [!warning] Diagram Alert
> Cross-section of the scrotum showing the nested fascial layers surrounding the testis and epididymis

#### Layers of the Scrotum
The scrotum consists of multiple distinct layers that are continuous with the layers of the anterior abdominal wall. From superficial to deep, these layers are:

1.  **Skin:** Thin and pigmented.
2.  **Dartos Muscle and Fascia:** A layer of smooth muscle that replaces the superficial fatty fascia (Camper's fascia) of the abdominal wall. It sends a median vertical septum inward to divide the scrotum into two compartments. 
    *   *Function:* In cold environments, the dartos contracts, making the scrotum short and corrugated to conserve heat. In warm environments, it relaxes, leaving the scrotum elongated and flaccid to dissipate heat.
3.  **External Spermatic Fascia:** Derived from the aponeurosis of the external oblique muscle.
4.  **Cremasteric Muscle and Fascia:** Derived from the internal oblique muscle.
5.  **Internal Spermatic Fascia:** Derived from the transversalis fascia.
6.  **Tunica Vaginalis (Parietal layer):** The serous sac derived from the embryonic processus vaginalis.

> **Mnemonic for the Layers of the Scrotum:**
> **S**ome **D**arn **E**nglishmen **C**alled **I**t **T**he Testis
> * **S**kin
> * **D**artos muscle/fascia
> * **E**xternal spermatic fascia
> * **C**remasteric muscle/fascia
> * **I**nternal spermatic fascia
> * **T**unica vaginalis

#### Blood Supply
The scrotal blood supply is arranged in a dense subcutaneous network with simple arteriovenous anastomoses, which facilitates efficient heat loss.
*   **Arterial Supply:** 
    *   *Anteriorly:* Superficial and deep external pudendal arteries (branches of the femoral artery). These branches run parallel to the rugae and **do not cross the median raphe**.
    *   *Posteriorly:* Posterior scrotal arteries (branches of the internal pudendal artery).
    *   *Deeply:* Cremasteric artery (branch of the inferior epigastric artery).
*   **Venous Drainage:** Follows the arterial network and drains primarily into the external pudendal veins and internal pudendal veins.

#### Nerve Supply
Because of its embryological origins, the nerve supply of the scrotum is strictly divided into an anterior domain and a posterior domain, separated by the ventral axial line. 

| Scrotal Region | Spinal Segment | Supplying Nerves |
| :--- | :--- | :--- |
| **Anterior One-Third** | L1 | • Ilioinguinal nerve<br>• Genital branch of the genitofemoral nerve |
| **Posterior Two-Thirds**| S3 | • Posterior scrotal branches (from pudendal nerve)<br>• Perineal branch of the posterior cutaneous nerve of thigh |

*Note: The Dartos muscle specifically receives its motor innervation from the genital branch of the genitofemoral nerve.*

#### Lymphatic Drainage
Lymphatic vessels from the scrotal skin drain exclusively into the ipsilateral [[Superficial inguinal lymph nodes]]. Importantly, scrotal lymphatics do not cross the median raphe. *(Note: This contrasts with the testis itself, which drains deeply into the para-aortic/lumbar lymph nodes).*

#### Clinical Anatomy
*   **Scrotal Edema:** Due to its highly lax skin and dependent (hanging) position, the scrotum is a very common site for fluid accumulation and marked edema in conditions like heart failure or renal failure.
*   **Sebaceous Cysts:** The abundance of hair follicles and highly active sebaceous glands makes the scrotal skin a frequent site for the development of sebaceous cysts.
*   **Spinal Anesthesia:** Because the anterior scrotum is supplied by L1 and the posterior scrotum by S3, achieving complete anesthesia of the entire scrotum is difficult. A spinal block must be administered proximal to the L1 spinal cord level to anesthetize the whole sac.
*   **Surgical Incisions:** Scrotal surgical incisions are generally made parallel to the cutaneous rugae. Because the blood vessels and lymphatics do not cross the median raphe, a single midline incision at the raphe is often utilized as a relatively avascular plane to access both scrotal compartments simultaneously.
*   **Penoscrotal Transposition:** A rare congenital anomaly where the scrotum is abnormally located superior and anterior to the penis, associated with defective genital tubercle development.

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
