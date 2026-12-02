window.RESEARCH={
  "clusters": [
    {
      "k": 2,
      "silhouette": 0.273,
      "stability_ARI": 0.976
    },
    {
      "k": 3,
      "silhouette": 0.239,
      "stability_ARI": 0.908
    },
    {
      "k": 4,
      "silhouette": 0.235,
      "stability_ARI": 0.985
    },
    {
      "k": 5,
      "silhouette": 0.23,
      "stability_ARI": 0.422
    }
  ],
  "profiles": {
    "2": [
      {
        "cluster": 1,
        "n": 1139,
        "quality": 4.248,
        "speed": 3.105,
        "value": 3.014,
        "spent": 87.131,
        "intent": 0.732
      },
      {
        "cluster": 2,
        "n": 1196,
        "quality": 1.86,
        "speed": 2.977,
        "value": 2.909,
        "spent": 59.561,
        "intent": 0.55
      }
    ],
    "3": [
      {
        "cluster": 1,
        "n": 1007,
        "quality": 4.357,
        "speed": 3.068,
        "value": 3.111,
        "spent": 88.683,
        "intent": 0.744
      },
      {
        "cluster": 2,
        "n": 716,
        "quality": 2.131,
        "speed": 3.211,
        "value": 1.675,
        "spent": 63.559,
        "intent": 0.496
      },
      {
        "cluster": 3,
        "n": 612,
        "quality": 1.881,
        "speed": 2.792,
        "value": 4.216,
        "spent": 58.275,
        "intent": 0.634
      }
    ],
    "4": [
      {
        "cluster": 1,
        "n": 542,
        "quality": 4.258,
        "speed": 1.836,
        "value": 3.472,
        "spent": 88.075,
        "intent": 0.723
      },
      {
        "cluster": 2,
        "n": 618,
        "quality": 1.935,
        "speed": 2.728,
        "value": 1.654,
        "spent": 61.596,
        "intent": 0.435
      },
      {
        "cluster": 3,
        "n": 537,
        "quality": 1.773,
        "speed": 3.188,
        "value": 4.242,
        "spent": 56.382,
        "intent": 0.663
      },
      {
        "cluster": 4,
        "n": 638,
        "quality": 4.088,
        "speed": 4.238,
        "value": 2.712,
        "spent": 85.261,
        "intent": 0.745
      }
    ],
    "5": [
      {
        "cluster": 1,
        "n": 588,
        "quality": 4.216,
        "speed": 4.17,
        "value": 2.75,
        "spent": 86.446,
        "intent": 0.748
      },
      {
        "cluster": 2,
        "n": 360,
        "quality": 1.992,
        "speed": 1.45,
        "value": 2.064,
        "spent": 61.945,
        "intent": 0.389
      },
      {
        "cluster": 3,
        "n": 431,
        "quality": 2.005,
        "speed": 4.046,
        "value": 1.803,
        "spent": 61.749,
        "intent": 0.55
      },
      {
        "cluster": 4,
        "n": 507,
        "quality": 4.323,
        "speed": 1.858,
        "value": 3.505,
        "spent": 89.068,
        "intent": 0.734
      },
      {
        "cluster": 5,
        "n": 449,
        "quality": 1.808,
        "speed": 3.2,
        "value": 4.45,
        "spent": 56.959,
        "intent": 0.675
      }
    ]
  },
  "best_k": 2,
  "drivers": [
    {
      "variable": "quality",
      "odds_ratio": 1.624,
      "low": 1.46,
      "high": 1.808,
      "VIF": 1.002
    },
    {
      "variable": "speed",
      "odds_ratio": 1.447,
      "low": 1.302,
      "high": 1.609,
      "VIF": 1.0
    },
    {
      "variable": "value",
      "odds_ratio": 1.68,
      "low": 1.509,
      "high": 1.87,
      "VIF": 1.002
    }
  ],
  "driver_test": {
    "n": 584,
    "auc": 0.683,
    "logloss": 0.603
  },
  "choice": {
    "coef": [
      0.918,
      -0.6787,
      0.7787,
      0.2536
    ],
    "n_train": 600,
    "n_test": 200,
    "auc": 0.75,
    "logloss": 0.571,
    "wtp_fast": 11.47,
    "wtp_recycled": 3.74
  },
  "maxdiff": {
    "features": [
      "Fast delivery",
      "Low price",
      "Premium design",
      "Easy returns",
      "Recycled material"
    ],
    "utilities": [
      0.474,
      0.51,
      0.321,
      0.086,
      0.0
    ],
    "shares": [
      0.2383,
      0.2471,
      0.2046,
      0.1617,
      0.1483
    ],
    "holdout_mean_nll": 2.477
  },
  "digital": [
    {
      "month": "Nov prior",
      "sessions": 92000,
      "orders": 3956,
      "spend": 31000,
      "search": 66,
      "positive": 74,
      "repeat": 36,
      "aov": 56,
      "conversion": 0.043,
      "revenue": 221536,
      "spend_per_order": 7.84,
      "revenue_spend_ratio": 7.15,
      "competitor_mentions": 173,
      "new_customers": 2532,
      "illustrative_CAC": 12.24
    },
    {
      "month": "Dec prior",
      "sessions": 94100,
      "orders": 4027,
      "spend": 32400,
      "search": 68,
      "positive": 73,
      "repeat": 36,
      "aov": 56,
      "conversion": 0.04279,
      "revenue": 225512,
      "spend_per_order": 8.05,
      "revenue_spend_ratio": 6.96,
      "competitor_mentions": 91,
      "new_customers": 2577,
      "illustrative_CAC": 12.57
    },
    {
      "month": "Jan",
      "sessions": 96200,
      "orders": 4098,
      "spend": 33800,
      "search": 70,
      "positive": 72,
      "repeat": 35,
      "aov": 56,
      "conversion": 0.0426,
      "revenue": 229488,
      "spend_per_order": 8.25,
      "revenue_spend_ratio": 6.79,
      "competitor_mentions": 91,
      "new_customers": 2664,
      "illustrative_CAC": 12.69
    },
    {
      "month": "Feb",
      "sessions": 98300,
      "orders": 4168,
      "spend": 35200,
      "search": 72,
      "positive": 71,
      "repeat": 35,
      "aov": 56,
      "conversion": 0.0424,
      "revenue": 233408,
      "spend_per_order": 8.45,
      "revenue_spend_ratio": 6.63,
      "competitor_mentions": 98,
      "new_customers": 2709,
      "illustrative_CAC": 12.99
    },
    {
      "month": "Mar",
      "sessions": 100400,
      "orders": 4237,
      "spend": 36600,
      "search": 74,
      "positive": 70,
      "repeat": 34,
      "aov": 57,
      "conversion": 0.0422,
      "revenue": 241509,
      "spend_per_order": 8.64,
      "revenue_spend_ratio": 6.6,
      "competitor_mentions": 121,
      "new_customers": 2796,
      "illustrative_CAC": 13.09
    },
    {
      "month": "Apr",
      "sessions": 102500,
      "orders": 4305,
      "spend": 38000,
      "search": 76,
      "positive": 69,
      "repeat": 34,
      "aov": 57,
      "conversion": 0.042,
      "revenue": 245385,
      "spend_per_order": 8.83,
      "revenue_spend_ratio": 6.46,
      "competitor_mentions": 90,
      "new_customers": 2841,
      "illustrative_CAC": 13.38
    },
    {
      "month": "May",
      "sessions": 104600,
      "orders": 4372,
      "spend": 39400,
      "search": 78,
      "positive": 68,
      "repeat": 33,
      "aov": 57,
      "conversion": 0.0418,
      "revenue": 249204,
      "spend_per_order": 9.01,
      "revenue_spend_ratio": 6.32,
      "competitor_mentions": 135,
      "new_customers": 2929,
      "illustrative_CAC": 13.45
    },
    {
      "month": "Jun",
      "sessions": 106700,
      "orders": 4439,
      "spend": 40800,
      "search": 80,
      "positive": 67,
      "repeat": 33,
      "aov": 57,
      "conversion": 0.0416,
      "revenue": 253023,
      "spend_per_order": 9.19,
      "revenue_spend_ratio": 6.2,
      "competitor_mentions": 138,
      "new_customers": 2974,
      "illustrative_CAC": 13.72
    },
    {
      "month": "Jul",
      "sessions": 108000,
      "orders": 4320,
      "spend": 42000,
      "search": 82,
      "positive": 67,
      "repeat": 32,
      "aov": 58,
      "conversion": 0.04,
      "revenue": 250560,
      "spend_per_order": 9.72,
      "revenue_spend_ratio": 5.97,
      "competitor_mentions": 109,
      "new_customers": 2938,
      "illustrative_CAC": 14.3
    },
    {
      "month": "Aug",
      "sessions": 113500,
      "orders": 4313,
      "spend": 45000,
      "search": 87,
      "positive": 65,
      "repeat": 31,
      "aov": 59,
      "conversion": 0.038,
      "revenue": 254467,
      "spend_per_order": 10.43,
      "revenue_spend_ratio": 5.65,
      "competitor_mentions": 99,
      "new_customers": 2976,
      "illustrative_CAC": 15.12
    },
    {
      "month": "Sep",
      "sessions": 119000,
      "orders": 4165,
      "spend": 51000,
      "search": 96,
      "positive": 62,
      "repeat": 30,
      "aov": 59,
      "conversion": 0.035,
      "revenue": 245735,
      "spend_per_order": 12.24,
      "revenue_spend_ratio": 4.82,
      "competitor_mentions": 118,
      "new_customers": 2916,
      "illustrative_CAC": 17.49
    },
    {
      "month": "Oct",
      "sessions": 125000,
      "orders": 4000,
      "spend": 56000,
      "search": 104,
      "positive": 57,
      "repeat": 28,
      "aov": 60,
      "conversion": 0.032,
      "revenue": 240000,
      "spend_per_order": 14.0,
      "revenue_spend_ratio": 4.29,
      "competitor_mentions": 97,
      "new_customers": 2880,
      "illustrative_CAC": 19.44
    }
  ],
  "pricing": [
    {
      "price": 15,
      "demand": 1.0,
      "revenue": 15.0,
      "too_cheap": 1.0,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 16,
      "demand": 1.0,
      "revenue": 16.0,
      "too_cheap": 1.0,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 17,
      "demand": 1.0,
      "revenue": 17.0,
      "too_cheap": 1.0,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 18,
      "demand": 1.0,
      "revenue": 18.0,
      "too_cheap": 1.0,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 19,
      "demand": 1.0,
      "revenue": 19.0,
      "too_cheap": 0.96403,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 20,
      "demand": 1.0,
      "revenue": 20.0,
      "too_cheap": 0.93105,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 21,
      "demand": 1.0,
      "revenue": 21.0,
      "too_cheap": 0.90364,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 22,
      "demand": 1.0,
      "revenue": 22.0,
      "too_cheap": 0.84325,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 23,
      "demand": 1.0,
      "revenue": 23.0,
      "too_cheap": 0.78116,
      "bargain": 1.0,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 24,
      "demand": 1.0,
      "revenue": 24.0,
      "too_cheap": 0.72077,
      "bargain": 0.99315,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 25,
      "demand": 1.0,
      "revenue": 25.0,
      "too_cheap": 0.62827,
      "bargain": 0.98458,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 26,
      "demand": 1.0,
      "revenue": 26.0,
      "too_cheap": 0.51692,
      "bargain": 0.97388,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 27,
      "demand": 1.0,
      "revenue": 27.0,
      "too_cheap": 0.4137,
      "bargain": 0.95161,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 28,
      "demand": 1.0,
      "revenue": 28.0,
      "too_cheap": 0.31606,
      "bargain": 0.91906,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 29,
      "demand": 1.0,
      "revenue": 29.0,
      "too_cheap": 0.24454,
      "bargain": 0.88266,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 30,
      "demand": 1.0,
      "revenue": 30.0,
      "too_cheap": 0.1743,
      "bargain": 0.81927,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 31,
      "demand": 1.0,
      "revenue": 31.0,
      "too_cheap": 0.10749,
      "bargain": 0.76103,
      "expensive": 0.0,
      "too_expensive": 0.0
    },
    {
      "price": 32,
      "demand": 0.99914,
      "revenue": 31.973,
      "too_cheap": 0.07409,
      "bargain": 0.69293,
      "expensive": 0.00086,
      "too_expensive": 0.0
    },
    {
      "price": 33,
      "demand": 0.99872,
      "revenue": 32.958,
      "too_cheap": 0.03812,
      "bargain": 0.60771,
      "expensive": 0.00385,
      "too_expensive": 0.0
    },
    {
      "price": 34,
      "demand": 0.997,
      "revenue": 33.898,
      "too_cheap": 0.0,
      "bargain": 0.52762,
      "expensive": 0.00771,
      "too_expensive": 0.0
    },
    {
      "price": 35,
      "demand": 0.99101,
      "revenue": 34.685,
      "too_cheap": 0.0,
      "bargain": 0.45011,
      "expensive": 0.01328,
      "too_expensive": 0.0
    },
    {
      "price": 36,
      "demand": 0.98672,
      "revenue": 35.522,
      "too_cheap": 0.0,
      "bargain": 0.35332,
      "expensive": 0.02784,
      "too_expensive": 0.0
    },
    {
      "price": 37,
      "demand": 0.97473,
      "revenue": 36.065,
      "too_cheap": 0.0,
      "bargain": 0.27109,
      "expensive": 0.04454,
      "too_expensive": 0.0
    },
    {
      "price": 38,
      "demand": 0.96188,
      "revenue": 36.552,
      "too_cheap": 0.0,
      "bargain": 0.19872,
      "expensive": 0.06981,
      "too_expensive": 0.0
    },
    {
      "price": 39,
      "demand": 0.94047,
      "revenue": 36.678,
      "too_cheap": 0.0,
      "bargain": 0.13876,
      "expensive": 0.10364,
      "too_expensive": 0.0
    },
    {
      "price": 40,
      "demand": 0.91306,
      "revenue": 36.522,
      "too_cheap": 0.0,
      "bargain": 0.09422,
      "expensive": 0.14775,
      "too_expensive": 0.0
    },
    {
      "price": 41,
      "demand": 0.87752,
      "revenue": 35.978,
      "too_cheap": 0.0,
      "bargain": 0.0531,
      "expensive": 0.20514,
      "too_expensive": 0.00128
    },
    {
      "price": 42,
      "demand": 0.8334,
      "revenue": 35.003,
      "too_cheap": 0.0,
      "bargain": 0.02827,
      "expensive": 0.25996,
      "too_expensive": 0.00214
    },
    {
      "price": 43,
      "demand": 0.78373,
      "revenue": 33.7,
      "too_cheap": 0.0,
      "bargain": 0.01328,
      "expensive": 0.3212,
      "too_expensive": 0.00428
    },
    {
      "price": 44,
      "demand": 0.72206,
      "revenue": 31.77,
      "too_cheap": 0.0,
      "bargain": 0.00514,
      "expensive": 0.39272,
      "too_expensive": 0.006
    },
    {
      "price": 45,
      "demand": 0.66296,
      "revenue": 29.833,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.4758,
      "too_expensive": 0.01071
    },
    {
      "price": 46,
      "demand": 0.59657,
      "revenue": 27.442,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.54946,
      "too_expensive": 0.02398
    },
    {
      "price": 47,
      "demand": 0.52677,
      "revenue": 24.758,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.63298,
      "too_expensive": 0.03726
    },
    {
      "price": 48,
      "demand": 0.44839,
      "revenue": 21.523,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.70278,
      "too_expensive": 0.0531
    },
    {
      "price": 49,
      "demand": 0.37602,
      "revenue": 18.425,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.7773,
      "too_expensive": 0.08009
    },
    {
      "price": 50,
      "demand": 0.30921,
      "revenue": 15.46,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.83769,
      "too_expensive": 0.11135
    },
    {
      "price": 51,
      "demand": 0.24797,
      "revenue": 12.646,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.88608,
      "too_expensive": 0.14775
    },
    {
      "price": 52,
      "demand": 0.18244,
      "revenue": 9.487,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.92206,
      "too_expensive": 0.18972
    },
    {
      "price": 53,
      "demand": 0.13833,
      "revenue": 7.331,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.95161,
      "too_expensive": 0.24368
    },
    {
      "price": 54,
      "demand": 0.09764,
      "revenue": 5.273,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.97388,
      "too_expensive": 0.30835
    },
    {
      "price": 55,
      "demand": 0.0651,
      "revenue": 3.58,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.98887,
      "too_expensive": 0.36745
    },
    {
      "price": 56,
      "demand": 0.04582,
      "revenue": 2.566,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.99486,
      "too_expensive": 0.44283
    },
    {
      "price": 57,
      "demand": 0.0257,
      "revenue": 1.465,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.99743,
      "too_expensive": 0.50749
    },
    {
      "price": 58,
      "demand": 0.01627,
      "revenue": 0.944,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 0.99914,
      "too_expensive": 0.58758
    },
    {
      "price": 59,
      "demand": 0.00728,
      "revenue": 0.43,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.65567
    },
    {
      "price": 60,
      "demand": 0.00343,
      "revenue": 0.206,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.72848
    },
    {
      "price": 61,
      "demand": 0.00086,
      "revenue": 0.052,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.78715
    },
    {
      "price": 62,
      "demand": 0.00043,
      "revenue": 0.027,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.8364
    },
    {
      "price": 63,
      "demand": 0.00043,
      "revenue": 0.027,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.8758
    },
    {
      "price": 64,
      "demand": 0.0,
      "revenue": 0.0,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.91306
    },
    {
      "price": 65,
      "demand": 0.0,
      "revenue": 0.0,
      "too_cheap": 0.0,
      "bargain": 0.0,
      "expensive": 1.0,
      "too_expensive": 0.94133
    }
  ],
  "audit": {
    "raw": 2400,
    "valid": 2335,
    "excluded": 65,
    "crm_matched": 2202,
    "crm_unmatched": 133,
    "crm_orphans": 2,
    "no_consent": 178,
    "joined": 2024,
    "joined_revenue": 398566.27,
    "weighted_intent": 0.6387,
    "unweighted_intent": 0.639,
    "effective_n": 2308.2
  }
};