import pandas as pd
import numpy as np
from scipy import stats

def load_social_data(file_path='data/social_network.csv'):
    df = pd.read_csv(file_path)
    return df

def calculate_engagement_metrics(df):
    engagement_components = df['likes_received'] + df['comments_received'] + df['shares']
    
    followers_plus_one = df['followers'] + 1
    
    engagement_raw = engagement_components / followers_plus_one
    
    engagement_scaled = engagement_raw * 100
    
    df['engagement_rate'] = engagement_scaled
    
    posts_plus_one = df['posts'] + 1
    
    likes_per_post = df['likes_received'] / posts_plus_one
    comments_per_post = df['comments_received'] / posts_plus_one
    shares_per_post = df['shares'] / posts_plus_one
    
    df['likes_per_post'] = likes_per_post
    df['comments_per_post'] = comments_per_post
    df['shares_per_post'] = shares_per_post
    
    return df

def analyze_follower_ratio(df):
    df['follower_ratio'] = df['followers'] / (df['following'] + 1)
    
    engagement_component = df['engagement_rate'] * 1000 * 0.3
    followers_component = df['followers'] * 0.5
    posts_component = df['posts'] * 0.2
    
    influence_raw = followers_component + engagement_component + posts_component
    
    influence_centered = influence_raw - influence_raw.mean()
    influence_std = influence_raw.std()
    
    influence_normalized = influence_centered / (influence_std + 0.001)
    
    influence_shifted = influence_normalized + 50
    
    df['influence_score'] = influence_shifted
    
    return df

def analyze_category_performance(df):
    category_stats = df.groupby('category').agg({
        'followers': ['mean', 'sum', 'max'],
        'engagement_rate': 'mean',
        'posts': 'mean',
        'influence_score': 'mean'
    }).round(2)
    
    category_stats.columns = ['avg_followers', 'total_followers', 'max_followers', 
                             'avg_engagement', 'avg_posts', 'avg_influence']
    
    return category_stats.sort_values('avg_influence', ascending=False)

def analyze_verified_users(df):
    verified = df[df['verified'] == True]
    unverified = df[df['verified'] == False]
    
    return {
        'verified': {
            'count': len(verified),
            'avg_followers': verified['followers'].mean(),
            'avg_engagement': verified['engagement_rate'].mean()
        },
        'unverified': {
            'count': len(unverified),
            'avg_followers': unverified['followers'].mean(),
            'avg_engagement': unverified['engagement_rate'].mean()
        }
    }

def calculate_influence_tiers(df):
    quartiles = df['influence_score'].quantile([0.25, 0.5, 0.75])
    
    def categorize(score):
        if score >= quartiles[0.75]:
            return 'Top Influencer'
        elif score >= quartiles[0.5]:
            return 'Mid-tier Influencer'
        elif score >= quartiles[0.25]:
            return 'Growing Creator'
        else:
            return 'New Creator'
    
    df['influence_tier'] = df['influence_score'].apply(categorize)
    
    tier_counts = df['influence_tier'].value_counts()
    
    return tier_counts.to_dict()

def analyze_content_performance(df):
    df['total_engagement'] = df['likes_received'] + df['comments_received'] + df['shares']
    
    top_liked = df.nlargest(5, 'likes_received')[['username', 'likes_received', 'posts']]
    top_commented = df.nlargest(5, 'comments_received')[['username', 'comments_received', 'posts']]
    top_shared = df.nlargest(5, 'shares')[['username', 'shares', 'posts']]
    
    return {
        'top_liked': top_liked.to_dict('records'),
        'top_commented': top_commented.to_dict('records'),
        'top_shared': top_shared.to_dict('records')
    }

def calculate_correlation_metrics(df):
    numeric_cols = ['followers', 'following', 'posts', 'likes_received', 
                   'comments_received', 'shares', 'engagement_rate', 'influence_score']
    
    correlation_matrix = df[numeric_cols].corr()
    
    return correlation_matrix

def analyze_growth_potential(df):
    age_factor = df['account_age_days'] + 1
    df['growth_potential'] = (df['following'] / (df['followers'] + 1)) * (1 / age_factor)
    
    high_potential = df[df['growth_potential'] > df['growth_potential'].median()]
    
    return {
        'avg_following': df['following'].mean(),
        'avg_account_age': df['account_age_days'].mean(),
        'high_potential_count': len(high_potential),
        'potential_users': high_potential.nlargest(10, 'growth_potential')[
            ['username', 'followers', 'following', 'account_age_days', 'growth_potential']
        ].to_dict('records')
    }

def identify_influencers(df, threshold=10000):
    influencers = df[df['followers'] >= threshold]
    
    influencers_by_category = influencers.groupby('category').size()
    
    return {
        'count': len(influencers),
        'by_category': influencers_by_category.to_dict(),
        'top_10': influencers.nlargest(10, 'influence_score')[
            ['username', 'category', 'followers', 'engagement_rate', 'influence_score']
        ].to_dict('records')
    }

def analyze_account_age_impact(df):
    age_groups = pd.cut(df['account_age_days'], bins=[0, 1000, 2000, 3000], 
                        labels=['New (<1000 days)', 'Established (1000-2000 days)', 'Veteran (>2000 days)'])
    
    df['age_group'] = age_groups
    
    age_stats = df.groupby('age_group', observed=True).agg({
        'followers': 'mean',
        'engagement_rate': 'mean',
        'influence_score': 'mean',
        'posts': 'mean'
    }).round(2)
    
    return age_stats.to_dict()

def calculate_virality_score(df):
    df['virality_score'] = (df['shares'] / (df['likes_received'] + 1)) * 100
    
    viral_threshold = df['virality_score'].quantile(0.9)
    viral_content = df[df['virality_score'] >= viral_threshold]
    
    return {
        'avg_virality': df['virality_score'].mean(),
        'viral_threshold': viral_threshold,
        'viral_users': viral_content.nlargest(10, 'virality_score')[
            ['username', 'shares', 'likes_received', 'virality_score']
        ].to_dict('records')
    }

def perform_comprehensive_analysis(df):
    df = calculate_engagement_metrics(df)
    df = analyze_follower_ratio(df)
    
    results = {
        'processed_data': df,
        'category_performance': analyze_category_performance(df),
        'verified_analysis': analyze_verified_users(df),
        'influence_tiers': calculate_influence_tiers(df),
        'content_performance': analyze_content_performance(df),
        'correlations': calculate_correlation_metrics(df),
        'growth_potential': analyze_growth_potential(df),
        'influencers': identify_influencers(df),
        'age_impact': analyze_account_age_impact(df),
        'virality': calculate_virality_score(df)
    }
    
    return results

if __name__ == '__main__':
    df = load_social_data()
    print(f"Loaded {len(df)} user records")
    
    results = perform_comprehensive_analysis(df)
    
    print("\nCategory Performance:")
    print(results['category_performance'])
