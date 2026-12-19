---
status: Done
tags: []
subject: Anatomy
topic: Male Genitalia
up: 722
---
# Testis
### Gross Anatomy and Position
The Testis is the primary male gonad, homologous to the ovary in females. It is a paired, oval-shaped organ suspended in the scrotum by the spermatic cord. 
*   **Orientation:** It lies obliquely in the scrotum, with its upper pole tilted forwards and laterally. The left testis normally hangs slightly lower than the right due to a longer spermatic cord.
*   **Dimensions & Size:** It measures roughly 3.75–5 cm in length, 2.5–3 cm in breadth, and 1.8–4 cm in anteroposterior thickness. An adult testis weighs 10–20 g and has an average volume of 15–25 ml.


### Coverings of the Testis
The testis is encased by three distinct coats (from superficial to deep):

| Layer | Description |
| :--- | :--- |
| **Tunica vaginalis** | The outermost serous layer derived from the embryonic processus vaginalis. It has a parietal layer lining the scrotum and a visceral layer covering the testis (except at the posterior border where vessels enter/exit). |
| **[[Tunica albuginea]]** | A dense, blue-white, fibrous collagenous capsule. At the posterior aspect, it projects inwards to form a thick, incomplete vertical septum known as the **mediastinum testis**. |
| **Tunica vasculosa** | The innermost highly vascular connective tissue coat that lines the internal lobules of the testis. |

> [!warning] Diagram Alert
> sagittal section of the testis showing its coverings, mediastinum testis, lobules, and the highly coiled seminiferous tubules

### Internal Structure and Microanatomy (Histology)
![Testis internal Structure](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4a/Testicle_hariadhi.svg/960px-Testicle_hariadhi.svg.png)
![internal anatomy of testes](https://i.pinimg.com/1200x/7f/c4/5d/7fc45dad76eac3960fe64b211b837f33.jpg)
*   **Testicular Lobules:** Connective tissue septa extend radially from the mediastinum testis to the capsule, dividing the testis into 200–300 incomplete lobules.
*   **Seminiferous Tubules:** Each lobule contains 1–4 highly coiled seminiferous tubules. When uncoiled, each tubule is about 60–80 cm long. This is the structural and functional site of spermatogenesis. They are lined by a complex stratified epithelium comprising:
    1.  **Spermatogenic cells:** Undergo maturation sequentially: Spermatogonia $\rightarrow$ Primary spermatocytes $\rightarrow$ Secondary spermatocytes $\rightarrow$ Spermatids $\rightarrow$ Spermatozoa.
    2.  **[[Sertoli cells]] (Supporting cells):** Tall columnar cells resting on the basement membrane. They nourish developing sperm, secrete Anti-Müllerian Hormone (AMH) and inhibin, and form tight junctions to create the **blood-testis barrier**, preventing immunological rejection of the haploid sperm.
*   **[[Leydig cells]] (Interstitial cells):** Polyhedral epithelioid cells located in the connective tissue stroma between the seminiferous tubules. They contain ==Reinke's crystals and lipofuscin pigment==, and they secrete testosterone under the control of Interstitial Cell-Stimulating Hormone (ICSH/LH). 

### The Duct System
Sperm travel through a specialized duct system to exit the testis:
1.  **Straight Tubules (Tubuli recti):** At the apices of the lobules, seminiferous tubules converge into 20–30 straight tubules.
2.  **Rete Testis:** The straight tubules enter the mediastinum testis and form an anastomosing, plexiform network called the rete testis.
3.  **Efferent Ductules (Vasa efferentia):** 12–30 highly coiled tubules emerge from the rete testis near the upper pole, piercing the tunica albuginea to carry sperm into the head of the epididymis.

### Blood Supply, Lymphatic Drainage, and Innervation
*   **Arterial Supply:** Primarily supplied by the ==**testicular artery** (a branch of the abdominal aorta given off at the L2 level)== #pgsurg . It pierces the tunica albuginea posteriorly and gives off centripetal branches.
*   **Venous Drainage:** Blood exits via the **pampiniform plexus** of veins. This plexus surrounds the testicular artery and acts as a counter-current heat exchanger, cooling the incoming arterial blood to keep the testis 2–4°C below core body temperature. The plexus condenses into testicular veins: 
    *   The **right testicular vein** drains directly into the inferior vena cava (IVC). #pgsurg 
    *   The **left testicular vein** drains perpendicularly into the left renal vein. #pgsurg 
*   **Lymphatic Drainage:** Because the testes develop high on the posterior abdominal wall, their lymphatics ascend along the testicular vessels to drain into the **pre-aortic and para-aortic lymph nodes** at the L2 lumbar level. 
*   **Nerve Supply:** Sympathetic fibers arise from the **T10 segment** of the spinal cord (via the renal and aortic plexuses). These fibers carry vasomotor tone and testicular pain sensation.

### Development and Descent
![[Development of Testis]]

### Clinical Anatomy
*   **[[Cryptorchidism]] (Undescended Testis):** Failure of the testis to complete its descent. This leads to impaired spermatogenesis (due to high body temperature), a higher risk of malignant tumors, and is often associated with an indirect inguinal hernia.
*   **Ectopic Testis:** The testis deviates from its normal path of descent. It may end up in the superficial fascia of the lower abdomen, the front of the thigh, the femoral canal, or the perineum.
*   **Hydrocele:** Abnormal accumulation of serous fluid within the cavity of the tunica vaginalis (often due to a patent processus vaginalis).
*   **Varicocele:** Dilatation and tortuosity of the pampiniform venous plexus ("bag of worms" appearance). It is significantly more common on the **left side** because the left testicular vein inserts at a 90-degree angle into the left renal vein, has a longer course, and can be compressed by a feces-loaded sigmoid colon.
*   **Testicular Tumors:** Germ cell tumors (e.g., Seminoma) are the most common. Functional tumors can arise from Leydig cells, leading to abnormal hormone production.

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
