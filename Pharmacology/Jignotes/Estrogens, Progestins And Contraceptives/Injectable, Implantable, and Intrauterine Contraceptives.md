---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 312
---

# Injectable, Implantable, and Intrauterine Contraceptives

> [!warning] Diagram Alert
> flowchart showing the classification of non-oral hormonal contraceptives into injectables, implants, intrauterine devices, and transdermal patches

#### **1. Injectable Contraceptives**
Injectable formulations offer a convenient, long-acting form of hormonal contraception. They are primarily based on long-acting [[progestins]].
*   **Common Agents**: Examples include the use of medroxyprogesterone.
*   **Pharmacodynamics & Delivery**: Administered via injection to form a localized depot that slowly releases the hormone into the systemic circulation over an extended period.
*   **Clinical Considerations & Drawbacks**:
    *   *Delayed Return of Fertility*: A significant drawback of [[injectable contraceptives]] is that the return of fertility takes several months after the discontinuation of the injections.

#### **2. Implantable Contraceptives**
Implants are inserted subdermally and provide a sustained, steady release of contraceptive hormones over a prolonged period.
*   **Classic Example - Norplant**:
    *   Consists of **6 capsules**.
    *   The active hormone contained within these capsules is **levonorgestrel**.
*   **Advantages**: Highly effective, long-term [[Human Immunodeficiency Virus#Contraception|contraception]] that relies entirely on provider insertion, eliminating the need for daily user compliance.

#### **3. Intrauterine Contraceptives (IUC/IUD)**
Intrauterine contraceptive devices provide localized hormone delivery directly to the target tissue or function mechanically to prevent pregnancy.
*   **Progestin-Impregnated Intrauterine Inserts**:
    *   **Example**: **Progestasert**.
    *   **Composition**: Contains **52 mg of levonorgestrel**.
    *   **Mechanism of Action**: Primarily acts locally on the endometrium to prevent implantation.
    *   **Duration of Efficacy**: The device remains effective for **5 years**.
    *   **Efficacy Note**: While highly effective for localized action, its overall systemic efficacy is rated slightly lower compared to certain other methods.

#### **4. Transdermal Contraceptive Patches**
A non-invasive alternative to daily oral pills, providing systemic hormone delivery via the transdermal route.
*   **Composition**: Contains a combination of a progestin (**norelgestromin**) and an estrogen (**ethinylestradiol**).
*   **Administration Schedule**:
    *   Applied as a transdermal patch **once weekly for 3 weeks**.
    *   This is followed by a **1-week gap** (patch-free week) to simulate the normal menstrual cycle and allow for withdrawal bleeding.
*   **Mechanism**: The steady transdermal absorption bypasses first-pass hepatic metabolism and provides continuous blood levels of contraceptive hormones.

### **Summary of Non-Oral Hormonal Contraceptives**

| Category | Delivery Method | Active Hormone(s) | Key Characteristics |
| :--- | :--- | :--- | :--- |
| **Injectables** | Depot Injection | Medroxyprogesterone, other Progestins | Long-acting; return to fertility is delayed by several months. |
| **Implants** | Subdermal Capsules | Levonorgestrel (e.g., Norplant) | Involves 6 capsules; provides continuous long-term hormone release. |
| **Intrauterine Inserts** | Intrauterine Device | Levonorgestrel (52 mg) (e.g., Progestasert) | Acts locally on the endometrium; effective for up to 5 years. |
| **Transdermal Patches** | Topical Patch | Norelgestromin + Ethinylestradiol | Applied weekly for 3 weeks, followed by a 1-week patch-free interval. |

**Mnemonic for Non-Oral Contraceptive Routes:**
**I**nject, **I**mplant, **I**nsert, **P**atch! $\rightarrow$ **"Triple I's are Perfect"**
*   **I**njectables (Medroxyprogesterone)
*   **I**mplants (Norplant)
*   **I**nserts (Intrauterine Device like Progestasert)
*   **P**atch (Transdermal Contraceptive)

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
