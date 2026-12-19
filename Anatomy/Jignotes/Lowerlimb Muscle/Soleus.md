---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 911
---

# Soleus

### Soleus Muscle

The **soleus** is a large, broad, flat, and powerful multipennate muscle situated deep to the gastrocnemius. Together with the gastrocnemius and the rudimentary plantaris, it forms the superficial group of the posterior compartment of the leg (the calf).

#### Anatomical Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | Has a characteristic **dome-shaped origin** from three sites: <br>• **Fibula:** Posterior aspect of the head and upper 1/4th of the posterior surface of the shaft.<br>• **Tibia:** Soleal line and middle 1/3rd of the medial border of the shaft.<br>• **Tendinous soleal arch:** A fibrous arch stretching between the tibia and fibula. |
| **Insertion** | The muscle fibers converge downwards to form a broad aponeurosis that fuses with the tendon of the gastrocnemius to form the massive **tendo calcaneus** (Achilles tendon). This inserts into the middle 1/3rd of the posterior surface of the **calcaneum**. |

#### Nerve Supply and Blood Supply
*   **Nerve Supply:** Innervated by the **[[Tibial nerve]]** (Root value: S1, S2).
*   **Blood Supply:** Primarily supplied by branches of the posterior tibial artery, peroneal (fibular) artery, and sural arteries.

#### Actions and Biomechanics
*   **Plantar Flexion:** It is a strong and dedicated plantar flexor of the foot at the ankle joint.
*   **Postural Role:** The soleus is fundamentally a postural muscle containing predominantly slow-twitch (Type I) red muscle fibers. It continuously works to steady the leg on the foot and prevent the body from falling forwards during standing. 
*   **The "Gear" Analogy:** In the mechanics of walking and running, the soleus overcomes the inertia of the body weight, acting like the *bottom gear* of a car. In contrast, the quicker-acting gastrocnemius increases the speed, acting like the *top gear*.

#### Clinical and Functional Anatomy
*   **The Peripheral Heart:** The soleus muscle is famously termed the "peripheral heart" of the lower limb. Its muscle belly contains large, thin-walled venous sinuses. When the soleus contracts during walking or moving, it mechanically pumps the venous blood upwards against gravity into the deep veins. Unidirectional blood flow is maintained by competent valves in the perforating veins. Failure of this calf pump mechanism is a primary contributor to the development of varicose veins and deep vein thrombosis (DVT).
*   **Homology:** Morphologically, the soleus is considered homologous to the flexor digitorum superficialis muscle of the front of the forearm in the upper limb.

> [!warning] Diagram Alert
> Posterior view of the leg with the gastrocnemius removed to show the dome-shaped origin of the soleus muscle from the tibia, fibula, and tendinous arch, and its insertion into the tendo calcaneus.

#### Mnemonics
> **S**oleus is for **S**tanding and **S**trolling (slow, postural, bottom gear).
> **G**astrocnemius is for **G**oing fast (jumping, running, top gear).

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
