import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def plot_category_performance(category_data, save_path='output/category_performance.png'):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    categories = category_data.index.tolist()
    avg_followers = category_data['avg_followers'].tolist()
    avg_influence = category_data['avg_influence'].tolist()
    
    x = np.arange(len(categories))
    width = 0.35
    
    ax1.bar(x - width/2, avg_followers, width, label='Avg Followers', color='#3498db', edgecolor='black')
    ax1.bar(x + width/2, avg_influence, width, label='Avg Influence', color='#e74c3c', edgecolor='black')
    ax1.set_xlabel('Category', fontsize=12)
    ax1.set_ylabel('Value', fontsize=12)
    ax1.set_title('Category Performance', fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, rotation=45, ha='right')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3, axis='y')
    
    engagement = category_data['avg_engagement'].tolist()
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(categories)))
    ax2.bar(categories, engagement, color=colors, edgecolor='black')
    ax2.set_xlabel('Category', fontsize=12)
    ax2.set_ylabel('Engagement Rate', fontsize=12)
    ax2.set_title('Engagement by Category', fontsize=14, fontweight='bold')
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
    ax2.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved category performance to {save_path}")

def plot_follower_distribution(df, save_path='output/follower_distribution.png'):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    ax1.hist(df['followers'], bins=20, color='steelblue', alpha=0.7, edgecolor='black')
    ax1.axvline(x=df['followers'].mean(), color='red', linestyle='--', linewidth=2, 
                label=f'Mean: {df["followers"].mean():.0f}')
    ax1.set_xlabel('Followers', fontsize=12)
    ax1.set_ylabel('Frequency', fontsize=12)
    ax1.set_title('Follower Distribution', fontsize=14, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    ax2.hist(df['engagement_rate'], bins=20, color='coral', alpha=0.7, edgecolor='black')
    ax2.axvline(x=df['engagement_rate'].mean(), color='red', linestyle='--', linewidth=2,
                label=f'Mean: {df["engagement_rate"].mean():.4f}')
    ax2.set_xlabel('Engagement Rate', fontsize=12)
    ax2.set_ylabel('Frequency', fontsize=12)
    ax2.set_title('Engagement Rate Distribution', fontsize=14, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved follower distribution to {save_path}")

def plot_verified_comparison(verified_data, save_path='output/verified_comparison.png'):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    labels = ['Verified', 'Unverified']
    followers = [verified_data['verified']['avg_followers'], verified_data['unverified']['avg_followers']]
    engagement = [verified_data['verified']['avg_engagement'], verified_data['unverified']['avg_engagement']]
    
    colors = ['#2ecc71', '#95a5a6']
    ax1.bar(labels, followers, color=colors, edgecolor='black')
    ax1.set_xlabel('User Type', fontsize=12)
    ax1.set_ylabel('Average Followers', fontsize=12)
    ax1.set_title('Followers by Verification Status', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')
    
    for i, v in enumerate(followers):
        ax1.text(i, v + 500, f'{v:.0f}', ha='center', fontweight='bold')
    
    ax2.bar(labels, engagement, color=colors, edgecolor='black')
    ax2.set_xlabel('User Type', fontsize=12)
    ax2.set_ylabel('Average Engagement Rate', fontsize=12)
    ax2.set_title('Engagement by Verification Status', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    for i, v in enumerate(engagement):
        ax2.text(i, v + 0.05, f'{v:.4f}', ha='center', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved verified comparison to {save_path}")

def plot_influence_tiers(tier_data, save_path='output/influence_tiers.png'):
    fig, ax = plt.subplots(figsize=(10, 6))
    
    tiers = list(tier_data.keys())
    counts = list(tier_data.values())
    
    colors = ['#e74c3c', '#f39c12', '#3498db', '#2ecc71']
    
    bars = ax.bar(tiers, counts, color=colors, edgecolor='black')
    
    for bar, count in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, 
                str(count), ha='center', fontsize=12, fontweight='bold')
    
    ax.set_xlabel('Influence Tier', fontsize=12)
    ax.set_ylabel('Number of Users', fontsize=12)
    ax.set_title('Distribution of Influence Tiers', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved influence tiers to {save_path}")

def plot_correlation_heatmap(correlation_matrix, save_path='output/correlation_heatmap.png'):
    fig, ax = plt.subplots(figsize=(12, 10))
    
    im = ax.imshow(correlation_matrix, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
    
    ax.set_xticks(range(len(correlation_matrix.columns)))
    ax.set_yticks(range(len(correlation_matrix.columns)))
    ax.set_xticklabels(correlation_matrix.columns, rotation=45, ha='right')
    ax.set_yticklabels(correlation_matrix.columns)
    
    for i in range(len(correlation_matrix.columns)):
        for j in range(len(correlation_matrix.columns)):
            text = ax.text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}',
                          ha='center', va='center', color='black', fontsize=8)
    
    plt.colorbar(im, ax=ax, label='Correlation Coefficient')
    ax.set_title('Correlation Heatmap', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved correlation heatmap to {save_path}")

def plot_top_influencers(df, save_path='output/top_influencers.png'):
    fig, ax = plt.subplots(figsize=(12, 8))
    
    top_10 = df.nlargest(10, 'influence_score')
    usernames = top_10['username'].tolist()
    scores = top_10['influence_score'].tolist()
    followers = top_10['followers'].tolist()
    
    colors = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(usernames)))
    
    bars = ax.barh(usernames[::-1], scores[::-1], color=colors[::-1], edgecolor='black')
    
    ax.set_xlabel('Influence Score', fontsize=12)
    ax.set_ylabel('Username', fontsize=12)
    ax.set_title('Top 10 Influencers', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved top influencers to {save_path}")

def plot_engagement_scatter(df, save_path='output/engagement_scatter.png'):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    ax1.scatter(df['followers'], df['engagement_rate'], c='blue', alpha=0.6, edgecolors='black', s=60)
    ax1.set_xlabel('Followers', fontsize=12)
    ax1.set_ylabel('Engagement Rate', fontsize=12)
    ax1.set_title('Followers vs Engagement Rate', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    
    ax2.scatter(df['posts'], df['engagement_rate'], c='green', alpha=0.6, edgecolors='black', s=60)
    ax2.set_xlabel('Number of Posts', fontsize=12)
    ax2.set_ylabel('Engagement Rate', fontsize=12)
    ax2.set_title('Posts vs Engagement Rate', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved engagement scatter to {save_path}")

def generate_all_social_charts(analysis_results):
    import os
    import sys
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.dirname(script_dir))
    os.makedirs('output', exist_ok=True)
    
    df = analysis_results['processed_data']
    
    try:
        plot_category_performance(analysis_results['category_performance'])
    except Exception as e:
        print(f"Error plotting category performance: {e}")
    
    try:
        plot_follower_distribution(df)
    except Exception as e:
        print(f"Error plotting follower distribution: {e}")
    
    try:
        plot_verified_comparison(analysis_results['verified_analysis'])
    except Exception as e:
        print(f"Error plotting verified comparison: {e}")
    
    try:
        plot_influence_tiers(analysis_results['influence_tiers'])
    except Exception as e:
        print(f"Error plotting influence tiers: {e}")
    
    try:
        plot_correlation_heatmap(analysis_results['correlations'])
    except Exception as e:
        print(f"Error plotting correlation heatmap: {e}")
    
    try:
        plot_top_influencers(df)
    except Exception as e:
        print(f"Error plotting top influencers: {e}")
    
    try:
        plot_engagement_scatter(df)
    except Exception as e:
        print(f"Error plotting engagement scatter: {e}")

if __name__ == '__main__':
    from analyzer import load_social_data, perform_comprehensive_analysis
    
    df = load_social_data()
    results = perform_comprehensive_analysis(df)
    generate_all_social_charts(results)
    print("All social network charts generated!")
